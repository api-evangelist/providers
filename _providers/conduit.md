---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Conduit Agentic Access
  operation_count: 50
  slug: conduit-agentic-access
  summary_line: 50 operations · 50 acting
api_count: 3
apis:
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Aevo Mainnet Prod 0 API from Conduit — 1 operation(s) for aevo mainnet prod 0.
  name: Conduit Aevo Mainnet Prod 0 API
  phrasing_intents:
  - id: postAevoMainnetProd0
    intent: Create an Aevo mainnet prod 0 node
    question: How do I create a node on Aevo mainnet prod 0?
  phrasing_ops: 1
  slug: conduit-aevo-mainnet-prod-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Aevo Testnet K1zx5a2ajj API from Conduit — 1 operation(s) for aevo testnet k1zx5a2ajj.
  name: Conduit Aevo Testnet K1zx5a2ajj API
  phrasing_intents:
  - id: postAevoTestnetK1zx5a2ajj
    intent: Create an Aevo testnet node
    question: How do I create a testnet Aevo node on K1zx5a2ajj?
  phrasing_ops: 1
  slug: conduit-aevo-testnet-k1zx5a2ajj-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Bob Mainnet 0 API from Conduit — 1 operation(s) for bob mainnet 0.
  name: Conduit Bob Mainnet 0 API
  phrasing_intents:
  - id: postBobMainnet0
    intent: Create a Bob mainnet 0 node
    question: How do I create a Bob mainnet 0 node?
  phrasing_ops: 1
  slug: conduit-bob-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Bob Sepolia Dm6uw0yhh3 API from Conduit — 1 operation(s) for bob sepolia dm6uw0yhh3.
  name: Conduit Bob Sepolia Dm6uw0yhh3 API
  phrasing_intents:
  - id: postBobSepoliaDm6uw0yhh3
    intent: Create a bob sepolia dm6uw0yhh3
    question: How do I create a bob sepolia dm6uw0yhh3 node?
  phrasing_ops: 1
  slug: conduit-bob-sepolia-dm6uw0yhh3-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Celes 8f2cp9klol API from Conduit — 1 operation(s) for celes 8f2cp9klol.
  name: Conduit Celes 8f2cp9klol API
  phrasing_intents:
  - id: postCeles8f2cp9klol
    intent: Create a celes 8f2cp9klol
    question: How do I create a celes 8f2cp9klol record?
  phrasing_ops: 1
  slug: conduit-celes-8f2cp9klol-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Chainbounty Wds7p7mqo6 API from Conduit — 1 operation(s) for chainbounty wds7p7mqo6.
  name: Conduit Chainbounty Wds7p7mqo6 API
  phrasing_intents:
  - id: postChainbountyWds7p7mqo6
    intent: Create a chainbounty wds7p7mqo6
    question: How do I create a chainbounty wds7p7mqo6?
  phrasing_ops: 1
  slug: conduit-chainbounty-wds7p7mqo6-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Codex Mainnet 4s9qf7vr0k API from Conduit — 1 operation(s) for codex mainnet 4s9qf7vr0k.
  name: Conduit Codex Mainnet 4s9qf7vr0k API
  phrasing_intents:
  - id: postCodexMainnet4s9qf7vr0k
    intent: Create a codex mainnet 4s9qf7vr0k
    question: How do I create a codex mainnet 4s9qf7vr0k?
  phrasing_ops: 1
  slug: conduit-codex-mainnet-4s9qf7vr0k-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Codex Testnet Vmc5bxalmp API from Conduit — 1 operation(s) for codex testnet vmc5bxalmp.
  name: Conduit Codex Testnet Vmc5bxalmp API
  phrasing_intents:
  - id: postCodexTestnetVmc5bxalmp
    intent: Create a codex testnet vmc5bxalmp
    question: How do I create a codex testnet vmc5bxalmp?
  phrasing_ops: 1
  slug: conduit-codex-testnet-vmc5bxalmp-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Conduit Demo Cdk G3 API from Conduit — 1 operation(s) for conduit demo cdk g3.
  name: Conduit Demo Cdk G3 API
  phrasing_intents:
  - id: postConduitDemoCdkG3
    intent: Create a Conduit demo CDK G3
    question: How do I create a Conduit demo CDK G3?
  phrasing_ops: 1
  slug: conduit-conduit-demo-cdk-g3-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Dia Lasernet Mainnet N208gs8dc3 API from Conduit — 1 operation(s) for dia lasernet mainnet n208gs8dc3.
  name: Conduit Dia Lasernet Mainnet N208gs8dc3 API
  phrasing_intents:
  - id: postDiaLasernetMainnetN208gs8dc3
    intent: Create a dia lasernet mainnet n208gs8dc3
    question: How do I create a dia lasernet mainnet n208gs8dc3?
  phrasing_ops: 1
  slug: conduit-dia-lasernet-mainnet-n208gs8dc3-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Doma Dev Ix58nm4rnd API from Conduit — 1 operation(s) for doma dev ix58nm4rnd.
  name: Conduit Doma Dev Ix58nm4rnd API
  phrasing_intents:
  - id: postDomaDevIx58nm4rnd
    intent: Create a doma dev ix58nm4rnd
    question: How do I create a doma dev ix58nm4rnd?
  phrasing_ops: 1
  slug: conduit-doma-dev-ix58nm4rnd-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Doma Mainnet Qvzsfv8nv0 API from Conduit — 1 operation(s) for doma mainnet qvzsfv8nv0.
  name: Conduit Doma Mainnet Qvzsfv8nv0 API
  phrasing_intents:
  - id: postDomaMainnetQvzsfv8nv0
    intent: Create a Doma Mainnet connection
    question: How do I connect to the Doma Mainnet network?
  phrasing_ops: 1
  slug: conduit-doma-mainnet-qvzsfv8nv0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Dust Mainnet 0 API from Conduit — 1 operation(s) for dust mainnet 0.
  name: Conduit Dust Mainnet 0 API
  phrasing_intents:
  - id: postDustMainnet0
    intent: Create a dust mainnet 0
    question: How do I create a dust mainnet 0?
  phrasing_ops: 1
  slug: conduit-dust-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Flynet Testnet 3s9g5ptucn API from Conduit — 1 operation(s) for flynet testnet 3s9g5ptucn.
  name: Conduit Flynet Testnet 3s9g5ptucn API
  phrasing_intents:
  - id: postFlynetTestnet3s9g5ptucn
    intent: Create a testnet Flynet node
    question: How do I create a testnet Flynet node?
  phrasing_ops: 1
  slug: conduit-flynet-testnet-3s9g5ptucn-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Flynet U82lq6zgmf API from Conduit — 1 operation(s) for flynet u82lq6zgmf.
  name: Conduit Flynet U82lq6zgmf API
  phrasing_intents:
  - id: postFlynetU82lq6zgmf
    intent: Create a flynet-u82lq6zgmf connection
    question: How do I create a flynet-u82lq6zgmf connection?
  phrasing_ops: 1
  slug: conduit-flynet-u82lq6zgmf-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Forknet API from Conduit — 1 operation(s) for forknet.
  name: Conduit Forknet API
  phrasing_intents:
  - id: postForknet
    intent: Create a forknet
    question: How do I create a forknet for my node?
  phrasing_ops: 1
  slug: conduit-forknet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Gravity Mainnet 0 API from Conduit — 1 operation(s) for gravity mainnet 0.
  name: Conduit Gravity Mainnet 0 API
  phrasing_intents:
  - id: postGravityMainnet0
    intent: Create a Gravity mainnet 0 node
    question: How do I create a Gravity mainnet 0 node?
  phrasing_ops: 1
  slug: conduit-gravity-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Hpp Mainnet Xeajiyxsci API from Conduit — 1 operation(s) for hpp mainnet xeajiyxsci.
  name: Conduit Hpp Mainnet Xeajiyxsci API
  phrasing_intents:
  - id: postHppMainnetXeajiyxsci
    intent: Create a mainnet HPP node
    question: How do I create a mainnet HPP node on Conduit?
  phrasing_ops: 1
  slug: conduit-hpp-mainnet-xeajiyxsci-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Hpp Sepolia Turdrv0107 API from Conduit — 1 operation(s) for hpp sepolia turdrv0107.
  name: Conduit Hpp Sepolia Turdrv0107 API
  phrasing_intents:
  - id: postHppSepoliaTurdrv0107
    intent: Create a TurdV0107 HPP node
    question: How do I create a TurdV0107 HPP node on Sepolia?
  phrasing_ops: 1
  slug: conduit-hpp-sepolia-turdrv0107-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Katana API from Conduit — 1 operation(s) for katana.
  name: Conduit Katana API
  phrasing_intents:
  - id: postKatana
    intent: Create a katana
    question: How do I create a new katana?
  phrasing_ops: 1
  slug: conduit-katana-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Katana Bokuto API from Conduit — 1 operation(s) for katana bokuto.
  name: Conduit Katana Bokuto API
  phrasing_intents:
  - id: postKatanaBokuto
    intent: Create a katana bokuto
    question: How do I create a wooden training sword for a katana?
  phrasing_ops: 1
  slug: conduit-katana-bokuto-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Lyra Mainnet 0 API from Conduit — 1 operation(s) for lyra mainnet 0.
  name: Conduit Lyra Mainnet 0 API
  phrasing_intents:
  - id: postLyraMainnet0
    intent: Create a Lyra mainnet 0 node
    question: How do I create a node on Lyra mainnet 0?
  phrasing_ops: 1
  slug: conduit-lyra-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Metal L2 Testnet 3bbzi9kufn API from Conduit — 1 operation(s) for metal l2 testnet 3bbzi9kufn.
  name: Conduit Metal L2 Testnet 3bbzi9kufn API
  phrasing_intents:
  - id: postMetalL2Testnet3bbzi9kufn
    intent: Create a metal L2 testnet 3bbzi9kufn
    question: How do I create a metal L2 testnet 3bbzi9kufn?
  phrasing_ops: 1
  slug: conduit-metal-l2-testnet-3bbzi9kufn-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Metal Mainnet 0 API from Conduit — 1 operation(s) for metal mainnet 0.
  name: Conduit Metal Mainnet 0 API
  phrasing_intents:
  - id: postMetalMainnet0
    intent: Create a metal mainnet 0 node
    question: How do I create a metal mainnet 0 node?
  phrasing_ops: 1
  slug: conduit-metal-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Mode Mainnet 0 API from Conduit — 1 operation(s) for mode mainnet 0.
  name: Conduit Mode Mainnet 0 API
  phrasing_intents:
  - id: postModeMainnet0
    intent: Create mode mainnet 0
    question: How do I create a mode mainnet 0 node?
  phrasing_ops: 1
  slug: conduit-mode-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Mode Sepolia Vtnhnpim72 API from Conduit — 1 operation(s) for mode sepolia vtnhnpim72.
  name: Conduit Mode Sepolia Vtnhnpim72 API
  phrasing_intents:
  - id: postModeSepoliaVtnhnpim72
    intent: Create a mode sepolia vtnhnpim72
    question: How do I create a mode sepolia vtnhnpim72?
  phrasing_ops: 1
  slug: conduit-mode-sepolia-vtnhnpim72-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Orderly L2 4460 Sepolia 8tc3sd7dvy API from Conduit — 1 operation(s) for orderly l2 4460 sepolia 8tc3sd7dvy.
  name: Conduit Orderly L2 4460 Sepolia 8tc3sd7dvy API
  phrasing_intents:
  - id: postOrderlyL24460Sepolia8tc3sd7dvy
    intent: Create an Orderly L2 4460 Sepolia node
    question: How do I create an Orderly L2 4460 Sepolia node?
  phrasing_ops: 1
  slug: conduit-orderly-l2-4460-sepolia-8tc3sd7dvy-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Orderly Mainnet 0 API from Conduit — 1 operation(s) for orderly mainnet 0.
  name: Conduit Orderly Mainnet 0 API
  phrasing_intents:
  - id: postOrderlyMainnet0
    intent: Create an Orderly Mainnet 0 node
    question: How do I create an Orderly Mainnet 0 node?
  phrasing_ops: 1
  slug: conduit-orderly-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Pepu V2 Mainnet 0 API from Conduit — 1 operation(s) for pepu v2 mainnet 0.
  name: Conduit Pepu V2 Mainnet 0 API
  phrasing_intents:
  - id: postPepuV2Mainnet0
    intent: Create a Pepu v2 mainnet 0
    question: How do I create a Pepu v2 mainnet 0 object?
  phrasing_ops: 1
  slug: conduit-pepu-v2-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Phala Mainnet 0 API from Conduit — 1 operation(s) for phala mainnet 0.
  name: Conduit Phala Mainnet 0 API
  phrasing_intents:
  - id: postPhalaMainnet0
    intent: Create a Phala mainnet 0 node
    question: How do I create a Phala mainnet 0 node?
  phrasing_ops: 1
  slug: conduit-phala-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Plume Mainnet 1 API from Conduit — 1 operation(s) for plume mainnet 1.
  name: Conduit Plume Mainnet 1 API
  phrasing_intents:
  - id: postPlumeMainnet1
    intent: Create a Plume mainnet 1 node
    question: How do I create a node on the Plume mainnet?
  phrasing_ops: 1
  slug: conduit-plume-mainnet-1-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Plume Testnet 1 API from Conduit — 1 operation(s) for plume testnet 1.
  name: Conduit Plume Testnet 1 API
  phrasing_intents:
  - id: postPlumeTestnet1
    intent: Create a Plume testnet 1 node
    question: How do I create a node on the Plume testnet?
  phrasing_ops: 1
  slug: conduit-plume-testnet-1-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Prod Testnet 0eakp60405 API from Conduit — 1 operation(s) for prod testnet 0eakp60405.
  name: Conduit Prod Testnet 0eakp60405 API
  phrasing_intents:
  - id: postProdTestnet0eakp60405
    intent: Create a prod testnet node
    question: How do I create a production testnet node on Conduit?
  phrasing_ops: 1
  slug: conduit-prod-testnet-0eakp60405-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Ronin Mainnet Bfz9fadqzl API from Conduit — 1 operation(s) for ronin mainnet bfz9fadqzl.
  name: Conduit Ronin Mainnet Bfz9fadqzl API
  phrasing_intents:
  - id: postRoninMainnetBfz9fadqzl
    intent: Create a Ronin mainnet endpoint
    question: How do I create a Ronin mainnet node endpoint?
  phrasing_ops: 1
  slug: conduit-ronin-mainnet-bfz9fadqzl-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Saigon Testnet Cc58e966ql API from Conduit — 1 operation(s) for saigon testnet cc58e966ql.
  name: Conduit Saigon Testnet Cc58e966ql API
  phrasing_intents:
  - id: postSaigonTestnetCc58e966ql
    intent: Create a Saigon testnet cc58e966ql
    question: How do I create a Saigon testnet cc58e966ql node?
  phrasing_ops: 1
  slug: conduit-saigon-testnet-cc58e966ql-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Sepolia Superseed 826s35710w API from Conduit — 1 operation(s) for sepolia superseed 826s35710w.
  name: Conduit Sepolia Superseed 826s35710w API
  phrasing_intents:
  - id: postSepoliaSuperseed826s35710w
    intent: Create a Sepolia superseed
    question: How do I generate a superseed for Sepolia?
  phrasing_ops: 1
  slug: conduit-sepolia-superseed-826s35710w-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Superseed Mainnet 0 API from Conduit — 1 operation(s) for superseed mainnet 0.
  name: Conduit Superseed Mainnet 0 API
  phrasing_intents:
  - id: postSuperseedMainnet0
    intent: Create a superseed mainnet 0
    question: How do I create a superseed mainnet 0?
  phrasing_ops: 1
  slug: conduit-superseed-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Tempo API from Conduit — 1 operation(s) for tempo.
  name: Conduit Tempo API
  phrasing_intents:
  - id: postTempo
    intent: Create a tempo
    question: How do I create a tempo for a node?
  phrasing_ops: 1
  slug: conduit-tempo-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Tempo Moderato API from Conduit — 1 operation(s) for tempo moderato.
  name: Conduit Tempo Moderato API
  phrasing_intents:
  - id: postTempoModerato
    intent: Create a tempo moderato
    question: How do I create a tempo moderato for a node?
  phrasing_ops: 1
  slug: conduit-tempo-moderato-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Varity Testnet Rroe52pwjp API from Conduit — 1 operation(s) for varity testnet rroe52pwjp.
  name: Conduit Varity Testnet Rroe52pwjp API
  phrasing_intents:
  - id: postVarityTestnetRroe52pwjp
    intent: Create a varity testnet rroe52pwjp
    question: How do I create a varity testnet rroe52pwjp?
  phrasing_ops: 1
  slug: conduit-varity-testnet-rroe52pwjp-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Zama Gateway Mainnet API from Conduit — 1 operation(s) for zama gateway mainnet.
  name: Conduit Zama Gateway Mainnet API
  phrasing_intents:
  - id: postZamaGatewayMainnet
    intent: Create a Zama gateway on mainnet
    question: How do I set up a Zama gateway on the mainnet?
  phrasing_ops: 1
  slug: conduit-zama-gateway-mainnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Zama Testnet 0 API from Conduit — 1 operation(s) for zama testnet 0.
  name: Conduit Zama Testnet 0 API
  phrasing_intents:
  - id: postZamaTestnet0
    intent: Create a Zama testnet 0 node
    question: How do I create a Zama testnet 0 node?
  phrasing_ops: 1
  slug: conduit-zama-testnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Zora Mainnet 0 API from Conduit — 1 operation(s) for zora mainnet 0.
  name: Conduit Zora Mainnet 0 API
  phrasing_intents:
  - id: postZoraMainnet0
    intent: Create a Zora mainnet 0 node
    question: How do I create a Zora mainnet 0 node for my project?
  phrasing_ops: 1
  slug: conduit-zora-mainnet-0-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Zora Sepolia 0thyhxtf5e API from Conduit — 1 operation(s) for zora sepolia 0thyhxtf5e.
  name: Conduit Zora Sepolia 0thyhxtf5e API
  phrasing_intents:
  - id: postZoraSepolia0thyhxtf5e
    intent: Create a zora sepolia 0thyhxtf5e
    question: How do I create a zora sepolia 0thyhxtf5e?
  phrasing_ops: 1
  slug: conduit-zora-sepolia-0thyhxtf5e-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Edu Chain Mainnet API from Conduit — 1 operation(s) for edu chain mainnet.
  name: Conduit Edu Chain Mainnet API
  phrasing_intents:
  - id: postEduChainMainnet
    intent: Create an education chain mainnet
    question: How do I create a mainnet for the education chain?
  phrasing_ops: 1
  slug: conduit-edu-chain-mainnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Edu Chain Testnet API from Conduit — 1 operation(s) for edu chain testnet.
  name: Conduit Edu Chain Testnet API
  phrasing_intents:
  - id: postEduChainTestnet
    intent: Create an education chain testnet
    question: How do I set up a testnet for educational blockchain chains?
  phrasing_ops: 1
  slug: conduit-edu-chain-testnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Elysium Testnet API from Conduit — 1 operation(s) for elysium testnet.
  name: Conduit Elysium Testnet API
  phrasing_intents:
  - id: postElysiumTestnet
    intent: Create an Elysium testnet
    question: How do I create an Elysium testnet on Conduit?
  phrasing_ops: 1
  slug: conduit-elysium-testnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Reya Cronos API from Conduit — 1 operation(s) for reya cronos.
  name: Conduit Reya Cronos API
  phrasing_intents:
  - id: postReyaCronos
    intent: Create a Reya Cronos node
    question: How do I create a Reya Cronos node?
  phrasing_ops: 1
  slug: conduit-reya-cronos-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Reya Network API from Conduit — 1 operation(s) for reya network.
  name: Conduit Reya Network API
  phrasing_intents:
  - id: postReyaNetwork
    intent: Create a Reya network
    question: How do I create a Reya network for my nodes?
  phrasing_ops: 1
  slug: conduit-reya-network-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Zircuit Mainnet API from Conduit — 1 operation(s) for zircuit mainnet.
  name: Conduit Zircuit Mainnet API
  phrasing_intents:
  - id: postZircuitMainnet
    intent: Create a Zircuit mainnet node
    question: How do I set up a Zircuit mainnet node?
  phrasing_ops: 1
  slug: conduit-zircuit-mainnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Base Mainnet API from Conduit, for base mainnet.
  name: Conduit Base Mainnet API
  slug: conduit-base-mainnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Base Sepolia API from Conduit, for base sepolia.
  name: Conduit Base Sepolia API
  slug: conduit-base-sepolia-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Dia Testnet Ywxw5ybu5j API from Conduit, for dia testnet ywxw5ybu5j.
  name: Conduit Dia Testnet Ywxw5ybu5j API
  slug: conduit-dia-testnet-ywxw5ybu5j-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Elysium Mainnet API from Conduit, for elysium mainnet.
  name: Conduit Elysium Mainnet API
  slug: conduit-elysium-mainnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Ethereum Mainnet API from Conduit, for ethereum mainnet.
  name: Conduit Ethereum Mainnet API
  slug: conduit-ethereum-mainnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Ethereum Sepolia API from Conduit, for ethereum sepolia.
  name: Conduit Ethereum Sepolia API
  slug: conduit-ethereum-sepolia-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Gensyn Mainnet API from Conduit, for gensyn mainnet.
  name: Conduit Gensyn Mainnet API
  slug: conduit-gensyn-mainnet-api
- baseURL: https://rpc.plume.org/YOUR_API_KEY
  baseurl_source: declared
  description: The JSON RPC Reference API from Conduit, for json rpc reference.
  name: Conduit JSON RPC Reference API
  slug: conduit-json-rpc-reference-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Robinhood Mainnet API from Conduit, for robinhood mainnet.
  name: Conduit Robinhood Mainnet API
  slug: conduit-robinhood-mainnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Robinhood Testnet API from Conduit, for robinhood testnet.
  name: Conduit Robinhood Testnet API
  slug: conduit-robinhood-testnet-api
- baseURL: https://mpp.conduit.xyz
  baseurl_source: declared
  description: The Aevo Mainnet Prod 0 API from Conduit — 1 operation(s) for aevo mainnet prod 0.
  name: Conduit Aevo Mainnet Prod 0 API
  phrasing_intents:
  - id: postAevoMainnetProd0
    intent: Create an Aevo mainnet prod 0 node
    question: How do I create a node on Aevo mainnet prod 0?
  phrasing_ops: 1
  slug: conduit-aevo-mainnet-prod-0-api
artifact_total: 128
collections:
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 API
  slug: open-conduit-aevo-mainnet-prod-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Aevo Testnet K1zx5a2ajj API
  slug: open-conduit-aevo-testnet-k1zx5a2ajj-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Bob Mainnet 0 API
  slug: open-conduit-bob-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Bob Sepolia Dm6uw0yhh3 API
  slug: open-conduit-bob-sepolia-dm6uw0yhh3-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Celes 8f2cp9klol API
  slug: open-conduit-celes-8f2cp9klol-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Chainbounty Wds7p7mqo6 API
  slug: open-conduit-chainbounty-wds7p7mqo6-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Codex Mainnet 4s9qf7vr0k API
  slug: open-conduit-codex-mainnet-4s9qf7vr0k-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Codex Testnet Vmc5bxalmp API
  slug: open-conduit-codex-testnet-vmc5bxalmp-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Conduit Demo Cdk G3 API
  slug: open-conduit-conduit-demo-cdk-g3-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Cypher Testnet Uvgtmiptr7 API
  slug: open-conduit-cypher-testnet-uvgtmiptr7-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Dia Lasernet Mainnet N208gs8dc3 API
  slug: open-conduit-dia-lasernet-mainnet-n208gs8dc3-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Doma Dev Ix58nm4rnd API
  slug: open-conduit-doma-dev-ix58nm4rnd-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Doma Mainnet Qvzsfv8nv0 API
  slug: open-conduit-doma-mainnet-qvzsfv8nv0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Dust Mainnet 0 API
  slug: open-conduit-dust-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Flynet Testnet 3s9g5ptucn API
  slug: open-conduit-flynet-testnet-3s9g5ptucn-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Flynet U82lq6zgmf API
  slug: open-conduit-flynet-u82lq6zgmf-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Forknet API
  slug: open-conduit-forknet-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Gravity Mainnet 0 API
  slug: open-conduit-gravity-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Hpp Mainnet Xeajiyxsci API
  slug: open-conduit-hpp-mainnet-xeajiyxsci-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Hpp Sepolia Turdrv0107 API
  slug: open-conduit-hpp-sepolia-turdrv0107-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Katana API
  slug: open-conduit-katana-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Katana Bokuto API
  slug: open-conduit-katana-bokuto-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Kewi Green Svxeewxcc5 API
  slug: open-conduit-kewi-green-svxeewxcc5-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Lyra Mainnet 0 API
  slug: open-conduit-lyra-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Metal L2 Testnet 3bbzi9kufn API
  slug: open-conduit-metal-l2-testnet-3bbzi9kufn-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Metal Mainnet 0 API
  slug: open-conduit-metal-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Mode Mainnet 0 API
  slug: open-conduit-mode-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Mode Sepolia Vtnhnpim72 API
  slug: open-conduit-mode-sepolia-vtnhnpim72-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Onyx 6l1k4gho61 API
  slug: open-conduit-onyx-6l1k4gho61-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Orderly L2 4460 Sepolia 8tc3sd7dvy API
  slug: open-conduit-orderly-l2-4460-sepolia-8tc3sd7dvy-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Orderly Mainnet 0 API
  slug: open-conduit-orderly-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Pepu V2 Mainnet 0 API
  slug: open-conduit-pepu-v2-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Phala Mainnet 0 API
  slug: open-conduit-phala-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Plume Mainnet 1 API
  slug: open-conduit-plume-mainnet-1-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Plume Testnet 1 API
  slug: open-conduit-plume-testnet-1-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Powerloom Mainnet V2 V52tbqo4if API
  slug: open-conduit-powerloom-mainnet-v2-v52tbqo4if-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Prod Testnet 0eakp60405 API
  slug: open-conduit-prod-testnet-0eakp60405-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Ronin Mainnet Bfz9fadqzl API
  slug: open-conduit-ronin-mainnet-bfz9fadqzl-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Saigon Testnet Cc58e966ql API
  slug: open-conduit-saigon-testnet-cc58e966ql-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Sepolia Superseed 826s35710w API
  slug: open-conduit-sepolia-superseed-826s35710w-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Sheer Tan Crawdad Ggq0xy4dvx API
  slug: open-conduit-sheer-tan-crawdad-ggq0xy4dvx-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Stratostack 8h1p47v0ck API
  slug: open-conduit-stratostack-8h1p47v0ck-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Stratostack Dpd6y4jwnm API
  slug: open-conduit-stratostack-dpd6y4jwnm-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Superposition 1v9rjalnat API
  slug: open-conduit-superposition-1v9rjalnat-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Superseed Mainnet 0 API
  slug: open-conduit-superseed-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Tempo API
  slug: open-conduit-tempo-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Tempo Moderato API
  slug: open-conduit-tempo-moderato-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Varity Testnet Rroe52pwjp API
  slug: open-conduit-varity-testnet-rroe52pwjp-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Zama Gateway Mainnet API
  slug: open-conduit-zama-gateway-mainnet-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Zama Testnet 0 API
  slug: open-conduit-zama-testnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Zora Mainnet 0 API
  slug: open-conduit-zora-mainnet-0-api
- collection_type: open
  name: Conduit Nodes Aevo Mainnet Prod 0 Zora Sepolia 0thyhxtf5e API
  slug: open-conduit-zora-sepolia-0thyhxtf5e-api
common:
- group: commercial
  href: https://artifacts.apis.io/conduit/finops/conduit-finops.yml
  title: ''
  type: FinOps
  url: finops/conduit-finops.yml
- group: design
  href: https://artifacts.apis.io/conduit/rules/conduit-rules.yml
  title: ''
  type: Spectral
  url: rules/conduit-rules.yml
- group: design
  href: https://artifacts.apis.io/conduit/json-ld/conduit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conduit-context.jsonld
- group: design
  href: https://artifacts.apis.io/conduit/vocabulary/conduit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conduit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/conduit/data-model/conduit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conduit-data-model.yml
- group: operate
  href: https://artifacts.apis.io/conduit/lifecycle/conduit-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/conduit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/conduit/errors/conduit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conduit-problem-types.yml
- group: other
  href: https://artifacts.apis.io/conduit/hosts/conduit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conduit-hosts.yml
- group: build
  href: https://artifacts.apis.io/conduit/integrations/conduit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/conduit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/conduit/vendors/conduit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conduit-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/conduit/plans/conduit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conduit-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/conduit/capabilities/conduit-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/conduit-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.conduit.xyz/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.conduit.xyz/blog/rss/
- group: other
  href: https://artifacts.apis.io/conduit/overlays/conduit-nodes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/conduit-nodes-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.conduit.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conduit.xyz
- group: docs
  title: ''
  type: APIReference
  url: https://docs.conduit.xyz/rpc-nodes/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.conduit.xyz/rpc-nodes/getting-started/get-api-key
- group: operate
  title: ''
  type: Support
  url: https://docs.conduit.xyz/faq
- group: company
  title: ''
  type: Blog
  url: https://www.conduit.xyz/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conduitxyz
- group: commercial
  title: ''
  type: Pricing
  url: https://www.conduit.xyz/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.conduit.xyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conduit.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conduit.xyz/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.conduit.xyz
- group: operate
  title: ''
  type: SLA
  url: https://www.conduit.xyz/sla
- group: auth
  title: ''
  type: Compliance
  url: https://www.conduit.xyz/compliance
- group: auth
  href: https://artifacts.apis.io/conduit/authentication/conduit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conduit-authentication.yml
- group: design
  href: https://artifacts.apis.io/conduit/errors/conduit-rpc-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/conduit-rpc-errors.yml
- group: design
  href: https://artifacts.apis.io/conduit/conventions/conduit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conduit-conventions.yml
- group: operate
  href: https://artifacts.apis.io/conduit/rate-limits/conduit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conduit-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/conduit/lifecycle/conduit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conduit-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/conduit/changelog/conduit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conduit-changelog.yml
- group: start
  href: https://artifacts.apis.io/conduit/sandbox/conduit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/conduit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/conduit/conformance/conduit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conduit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/conduit/mcp/conduit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conduit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/conduit/skills/conduit-rpc-gateway.md
  title: ''
  type: AgentSkill
  url: skills/conduit-rpc-gateway.md
- group: agent
  href: https://artifacts.apis.io/conduit/well-known/conduit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conduit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/conduit/well-known/conduit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conduit-security.txt
- group: agent
  href: https://artifacts.apis.io/conduit/llms/conduit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conduit-llms.txt
- group: agent
  href: https://artifacts.apis.io/conduit/agentic-access/conduit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conduit-agentic-access.yml
- group: auth
  title: ''
  type: Security
  url: https://www.conduit.xyz/compliance
- group: auth
  href: https://artifacts.apis.io/conduit/security/conduit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/conduit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/conduit/security/conduit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conduit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conduit/security/conduit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conduit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conduit.xyz
- group: commercial
  href: https://artifacts.apis.io/conduit/terms/conduit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conduit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conduit/privacy/conduit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conduit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conduit/compliance/conduit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conduit-compliance.yml
- group: other
  href: https://artifacts.apis.io/conduit/eligibility/conduit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conduit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/conduit/data-license/conduit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conduit-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/conduitxyz/skills
created: '2026-07-17'
description: Conduit is a blockchain infrastructure provider that lets teams design, deploy, and operate production-grade rollups (OP Stack, Arbitrum Orbit, Agglayer CDK) without running the chain themselves — "you build the product, we run the chain." It offers self-serve rollup deployment, the G3 sequencer, managed high-performance RPC nodes across 60+ networks, a bundled block explorer, account-abstraction bundlers, gas sponsorship, and bridged USDC. Developers reach the JSON-RPC endpoints with an API key appended to the RPC URL, or through the agentic Machine Payments Protocol (MPP) gateway at mpp.conduit.xyz that authenticates with USDC payment channels on Tempo. Conduit powers chains for Aevo, Zora, Mode, and others, and is backed by Paradigm.
finops:
- has_sources: true
  method: derived
  name: Conduit Finops
  primary_unit: subscription
  service_category: ''
  slug: conduit-finops
  template: false
image: https://cdn.prod.website-files.com/66697b36164b98f5f5be828b/68556c0d0fcffff1c39b51c8_conduit-og_image-home.png
json_schemas:
- name: alchemy_getTransactionReceipts_Param_block
  property_count: 1
  slug: conduit-alchemy-get-transaction-receipts-param-block
- name: ReceiptInfo
  property_count: 27
  slug: conduit-receipt-info
jsonld:
- class_count: 36
  name: Conduit Context
  property_count: 138
  slug: conduit-context
layout: provider
mcp_servers:
- description: 'Official hosted MCP server for the Conduit documentation. Connect any MCP client (Claude Code, Cursor, etc.) to search the docs. Verified live: an initialize handshake returns serverInfo fern-docs-mcp'
  name: Conduit MCP Server
  slug: fern-docs-mcp-server
modified: '2026-10-06'
name: Conduit
nav: Providers
network: true
overview: 'Conduit publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Aevo Mainnet Prod 0 API, Aevo Testnet K1zx5a2ajj API, Bob Mainnet 0 API, and 58 more. Tagged areas include Company, Crypto Infrastructure, Blockchain, Rollup, and RPC Nodes.


  The Conduit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Conduit''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 47 more developer resources.'
plans:
- name: Conduit Plans Pricing
  plan_count: 11
  slug: conduit-plans-pricing
- name: Conduit Price Estimates
  plan_count: 0
  slug: conduit-price-estimates
random_paper: 2
rate_limits:
- limit_count: 3
  name: Conduit Rate Limits
  slug: conduit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Conduit API Rules
  rule_count: 30
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 6
  slug: conduit-rules
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.69
  coverage:
    artifact_dirs: 46
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 58.9
    developer_ergonomics: 60.5
    discoverability: 80.0
    operational_transparency: 83.3
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 1.7
      derived: 0
      marker_coverage: 100.0
      total: 60
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/conduit/conduit-2026-07-25T210242.png
security:
- kind: authentication
  name: Conduit Authentication
  slug: conduit-authentication
  summary_line: apiKey/mpp-payment-channel · 2 schemes
- kind: domain-security
  name: Conduit Domain Security
  slug: conduit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Conduit Vulnerability Disclosure
  slug: conduit-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Conduit Trust Center
  slug: conduit-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 1
skills:
- name: conduit-rpc-gateway
  slug: conduit-rpc-gateway
slug: conduit
tags:
- Company
- Crypto Infrastructure
- Blockchain
- Rollup
- RPC Nodes
- Web3
- Ethereum
- Node Infrastructure
website: https://conduit.xyz
---
