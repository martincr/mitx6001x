    n = HAND_SIZE
    hand = {}

    while True:
        cmd = str(input('Enter n to deal a new hand, r to replay the last hand, or e to end game:'))
        # new hand
        if cmd == 'n':
            hand = dealHand(n)
            while cmd not in ('u', 'c'):    # TODO: optimization
                cmd = str(input('Enter u to have yourself play, c to have the computer play:'))
                if cmd not in ('u', 'c'):
                    print('Invalid command.')
            if cmd == 'u':
                playHand(hand, wordList, n)
            elif cmd == 'c':
                compPlayHand(hand, wordList, n)
        # replay
        elif cmd == 'r':
            if not hand:
                print('You have not played a hand yet. Please play a new hand first!')
            else:
                while cmd not in ('u', 'c'):    # TODO: optimization
                    cmd = str(input('Enter u to have yourself play, c to have the computer play:'))
                    if cmd not in ('u', 'c'):
                        print('Invalid command.')
                if cmd == 'u':
                    playHand(hand, wordList, n)
                elif cmd == 'c':
                    compPlayHand(hand, wordList, n)
        # exit
        elif cmd == 'e':
            break
        # invalid cmd
        else:
            print('Invalid command.')