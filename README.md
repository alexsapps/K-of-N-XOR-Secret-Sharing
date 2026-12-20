# K-of-N XOR Secret Sharing

`K`-of-`N` secret sharing optimized for easy auditability of code.
[Skip to technical description and context](#technical-description-and-context).

## Practical introduction

So, you want to be prepared in case you forget an important secret? This can help you!

You could just write your secret on a piece of paper and give it to a friend, but then they have your secret. You
could hide it in your closet, but even then, the police or other attacker may find it.

A great solution is to use a *secret sharing* algorithm. When you give your secret to such an algorithm, it splits
it into many pieces called *shares* that you can give to your friends and/or store in various secure places, called
*shareholders*. Later, when you forget or misplace your secret, you can combine those shares using a corresponding
algorithm to get your secret back.

Secret sharing algorithms are sometimes smart enough to require only a subset of the shares to recombine the secret.
The code in this project produces 5 shares and requires exactly 3 of them to get the secret back. Having any 1 or 2
shares reveals nothing about the secret. However, by only requiring 3, you won't lose your secret even if 2 of your 5
shares are unavailable (shareholders can or die, turn on you, misplace their share, etc).

You may not want to trust just any shmuck's code not to steal your secret. Unfortunately, no reputable organizations
offer a secret sharing solution, and it would require a lot of effort to verify that solutions published by individuals
on the internet are safe.

That's where this project comes in. You can write your own algorithm
[using Chat GPT with our prompt](docs/chatgpt-prompt.md). However, since Chat GPT can make mistakes, you may prefer to
ask your computer-whiz friend to verify that our tiny and simple algorithms are safe, since I tested them already.

(Note that while being tiny and simple allows these algorithms to be easily verifiable by you or your nerdy friends, there is a small drawback that it requires shareholders to store more data--but it's still such a small amount of data that it shouldn't matter.)

Now, let's get started!

## Practical instructions

To familiarize yourself with the process, take a look at how our algorithms work by learning
[how to use this code](#code-usage).

To make use of this scheme, you'll want to introduce secret sharing to your shareholders and see who is willing to help
you.
Check out the [Privacy and security considerations](#privacy-and-security-considerations) section of this document for
some tips on choosing shareholders.
Remember, shareholders may be a mix of humans and physical locations. For example, one shareholder might be your lockbox
at the bank containing a printout its share(s). Another shareholder might be your friend whom you've asked (using a secure
channel) to keep their share(s) in an entry in their password manager.

Introducing the concept of secret sharing to your trusted contacts and efficiently distributing shares to them can be
complicated. Check out the [Share Distribution Message Templates](docs/distribution-msg-templates.md) to facilitate
coordination with shareholders. You can start by sending out the "invitation" message to people you trust until you have
5 shareholders confirmed.
Having your 5 shareholders confirmed before entering your secret into any algorithm may make the process simpler and
more secure; you probably won't want to keep multiple shares floating around in insecure locations while you wait for
potential shareholders to confirm.

Next, run the secret sharing *splitting* algorithm to obtain the shares. It is highly recommended to run the
*combining* algorithm as well to test that it gives back your secret.

Finally send "distribution" message to the confirmed shareholders, and follow up with them to make sure they have
saved their share.

That's it! Now, if you forget your secret, just ask your shareholders to provide you with their shares. As long as 3 of them do so, you will have your secret.

## Code usage

First, [install Python](https://www.google.com/search?q=install+python) if you don't already have it.
Then download the Python files in the [`b64`](b64) folder of this repo and follow the below example.

The scripts in the [`b64`](b64) folder write shares in base64, which is more compact than hex. The original hex
versions are kept in the [`hex`](hex) folder for reference and for combining shares that were made with them; see
[`hex/README.md`](hex/README.md). Shares made by one version can only be combined with that same version.

### Splitting

After identifying `N=5` shareholders (e.g. trusted friends or places), run the splitting code to obtain codes for each
of them:

```
$ python3 ./b64/3of5-XOR-Split.py
Enter the secret to be split: 🔥Secret🔥
Shareholder 1:
  Set A: sj2TfEV8zpe+dw5E94M=
  Set B: nQqyWdWZ1h0Vs7lFcYg=
  Set C: ADQx/2bi8zcMos045Dk=
  Set D: qmTPzctq8lI43kNc1ZY=
  Set E: /SbTcyz3Qdi7eza77KI=
  Set F: Zb3Z1aVJo9trlgt6K1I=

Shareholder 2:
  Set A: 7eKSlzGPVJODIvzwydk=
  Set B: cjADF12wGdWTgsC8t8Q=
  Set C: g0WFDrzbAY2ejslLyZY=
  Set G: opl/70BTtdYynItKo5I=
  Set H: JHgYpJqmCzIv6pX6YUo=
  Set I: 6+hD1ZnuqRoOxYFwbfM=

Shareholder 3:
  Set A: r0CVTieW+XZYIQIrqv8=
  Set D: z+ZKDeVp8hyBYCJD9Tk=
  Set E: pNoAZsTRo0fN3bxHPnk=
  Set G: TqszmQyyTF2xbOlM/Sw=
  Set H: M0c5seny73rnB8iQP6E=
  Set J: gTb/fjkRYdsrHMUCo0w=

Shareholder 4:
  Set B: H6Ul69tMrLrjRYlmUuk=
  Set D: lR0RZX1mYzzcypGAtAo=
  Set F: BidvnLsDdgojyUcuxTw=
  Set G: HK3Y0x+EmvnmhJKZyhs=
  Set I: TGz0DroKbzeqhVaMxDk=
  Set J: KgZNtzhTtgVoHGt5G7o=

Shareholder 5:
  Set C: c+4gVIlckcj3WPTsuQo=
  Set E: qWNHsLtDge0T0npjRn4=
  Set F: kwUi7E0vtqMtK7zLess=
  Set H: 56C1sCAxhzqtma31yk4=
  Set I: VxsjfnCBpV/BNCdjPW8=
  Set J: W68mbFIntKwmdF7kLFM=

$
```

Then distribute the codes to the shareholders. See the [Practical usage](#practical-instructions) section of this document for
guidance.

### Combining

Enter any 3 shares from the same set. To do this, you might obtain the full list of shares from each of 3 shareholders, and then identify the letter that occurs in each of them and use the shares for that set. For example, shareholders #2, #3 and #5 all have shares for set "H".

```
$ python3 ./b64/3ofN-XOR-combine.py
Enter 3 shares (base64 format) to reconstruct the secret:
Share 1: JHgYpJqmCzIv6pX6YUo=
Share 2: M0c5seny73rnB8iQP6E=
Share 3: 56C1sCAxhzqtma31yk4=

Reconstructed Secret: 🔥Secret🔥
$
```

## Privacy and security considerations

* Human shareholders should have good "operational security"; they should be people you trust not to get hacked.
Examples of good practices of operational security include locking devices when not in use, keeping hardware and
software updated, using password managers properly, generally avoiding spyware, and being on the lookout for social
engineering attacks.
They should also be organized enough not to lose their share.
* Choose your human shareholders carefully so they will have a difficult time colluding to reconstruct your secret
without your permission.
* It is recommended to download these python files onto your computer and verify their contents yourself before running.
You'll have to trust the Python CLI / Standard Library of course, but this project contains no 3rd party
dependencies and does not require running any build scripts. If concerned about trojan source attacks, consider asking
Chat GPT to [regenerate this code from the same prompts](docs/chatgpt-prompt.md).
* Consider saving a backup of the code so you won't lose the ability to combine your secret in case this code is altered
in a backward-incompatible way or removed or made unavailable from its publicly hosted location. The
[distribution message template](docs/distribution-msg-templates.md) already instructs the shareholder to save a link to
the code with an english description as a backup
(sending the full code could bog down people's password manager data which is re-synced on every access in some cases,
or could cause issues with max-length limits on messaging apps).
* When distributing codes to trusted contacts, use a [privacy focused messaging app][priv-msg-app] with end-to-end
encryption.
* Only use this code and enter your secret on a device that you trust.
* Consider how you will keep the shares secret. Human shareholders are susceptible to social engineering and phishing.
* Note that even individual shares reveal the length of your secret.
* You may wish to keep the set of shareholders secret. Consider how you will guard this secret without foretting who the
shareholders are.

[priv-msg-app]: https://www.google.com/search?q=privacy+focused+messaging+app

## Technical description and context

`K`-of-`N` secret sharing is commonly implemented as [Shamir's Secret Sharing](https://en.wikipedia.org/wiki/Shamir%27s_secret_sharing) which "is an efficient secret sharing algorithm for distributing private information (the "secret") among a group. The secret cannot be revealed unless a quorum of the group acts together to pool their knowledge. To achieve this, the secret is mathematically divided into parts (the "shares") from which the secret can be reassembled only when a sufficient number of shares are combined."

However, as of this writing, [trustworthy implementations of Shamir's are lacking](https://www.reddit.com/r/cryptography/comments/1et5hy0/shamirs_secret_sharing_for_common_people/).

Here, instead of using Shamir's, we use XOR for secret sharing because it is much easier for any programmer to audit the code and trust it for their own purposes.

Since XOR requires all shares to be present, and we want to account for some being unavailable, this implementation's splitting function generates a *set* of XOR shares for every combination of `K` out of `N` total shareholders (`K<N`). So, for example, any 3 out of 5 shares can recover the secret. (A shareholder is typically a trusted friend or location responsible for maintaining a copy of their share, or in this case, their shares.)

The drawback to this approach is you have to give each shareholder multiple shares to keep track of instead of just one. This should be fine for many use cases because the values are small (assuming the secret is small) and not too numerous (assuming small `N`). For example, with `N=7` shareholders, the worst possible choices of `K` (3 and 4) result in 35 shares per shareholder. For `N=5` and `K` of 2 or 3, we need just 10 shares per shareholder.

Shares are printed out grouped by the intended shareholder for convenient dissemination, and labelled with the set for future reconstruction of the secret. The shareholders are numbered and the sets are labelled by letters of the alphabet.

Thanks [sandassure](https://www.reddit.com/user/sandassure/) (and [Cryptizard](https://www.reddit.com/user/Cryptizard/)) for [the idea](https://www.reddit.com/r/cryptography/comments/1et5hy0/comment/lm3sz9j/), and thanks ChatGPT for the implementation (but not for suggesting a deterministic random function...lol) !

Currently there is support for `K`=3; `N`=5 only.
