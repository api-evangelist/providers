---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/klar/security/klar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klar-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/klar/well-known/klar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klar-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://klar.mx
- group: start
  title: ''
  type: SignUp
  url: https://signup.klar.mx
- group: operate
  title: ''
  type: Support
  url: https://klar.mx/contacta-a-klar
- group: operate
  title: ''
  type: HelpCenter
  url: https://klar.mx/soporte-faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klar.mx/klar-legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klar.mx/aviso-de-privacidad
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/klar-mx
- group: company
  title: ''
  type: PressRoom
  url: https://klar.mx/sala-de-prensa
- group: company
  title: ''
  type: Careers
  url: https://klar.mx/bolsa-de-trabajo
- group: auth
  title: ''
  type: SecurityOverview
  url: https://klar.mx/seguridad
- group: agent
  href: https://artifacts.apis.io/klar/llms/klar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klar-llms.txt
- group: other
  href: https://artifacts.apis.io/klar/privacy/klar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klar-privacy-policy.yml
created: '2026-07-17'
description: Klar is a Mexican digital financial services platform (neobank) headquartered in Mexico City with engineering in Berlin, serving roughly 7 million customers. Regulated by Mexico's CNBV, Klar offers a deposit account with yield, a no-annual-fee credit card, a secured (garantizada) credit card, the metal Platino card, personal loans, investment products, and Chubb-underwritten life and fraud insurance, plus cashback and interest-free-months (MSI) benefits. It also runs Klar Empresarial for business customers, partnered with Uber to launch the Uber Card in Mexico, and announced the acquisition of mortgage fintech Yave. Klar's product surface is delivered entirely through its consumer mobile app and website; as of this profile Klar publishes NO public developer portal, API reference, SDKs, or sandbox, and no OpenAPI, AsyncAPI, or webhook surface could be found. Third-party access to Klar accounts is generally brokered through Latin American open-finance aggregators (Belvo, Pluggy,
  Plaid) rather than a first-party Klar API. Klar does operate a public GitHub organization (klar-mx), but its repositories are internal infrastructure and DevOps tooling and forks, not client libraries for a Klar API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/klar.png
layout: provider
modified: '2026-07-19'
name: Klar
nav: Providers
network: true
overview: 'Klar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Neobank, Banking, and Credit Cards.


  Klar''s developer surface includes signup flow, support, and 12 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klar/klar-2026-07-25T223928.png
security:
- kind: domain-security
  name: Klar Domain Security
  slug: klar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: klar
tags:
- Company
- Fintech
- Neobank
- Banking
- Credit Cards
- Consumer Lending
- Investment
- Insurance
- Mexico
- Latin America
website: https://klar.mx
---
