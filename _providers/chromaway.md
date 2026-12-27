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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/chromaway/security/chromaway-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chromaway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chromaway/well-known/chromaway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chromaway-security.txt
- group: agent
  href: https://artifacts.apis.io/chromaway/well-known/chromaway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chromaway-well-known.yml
- group: other
  href: https://artifacts.apis.io/chromaway/hosts/chromaway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chromaway-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chromaway.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://chromaway.com/news
- group: other
  title: ''
  type: Leadership
  url: https://chromaway.com/team
- group: company
  title: ''
  type: Blog
  url: https://blog.chromaway.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://blog.chromaway.com/tag/getting-started/
- group: auth
  href: https://artifacts.apis.io/chromaway/security/chromaway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chromaway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chromaway/security/chromaway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chromaway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chromaway.com/
- group: other
  href: https://artifacts.apis.io/chromaway/privacy/chromaway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chromaway-privacy-policy.yml
coverage:
  checked: '2026-10-08'
  detail: The company provides blockchain infrastructure but does not expose a public developer API or documentation.
  evidence:
  - status: 200
    url: https://chromaway.com/
  reason: not-a-software-company
  state: none
created: '2026-10-08'
description: ChromaWay is a blockchain pioneer and venture builder founded in 2012, known for creating the relational blockchain platform Chromia. The company offers blockchain infrastructure, verifiable AI pipelines, and professional services, partnering with enterprises and governments to build decentralized applications and digital assets. It focuses on innovation, consulting, and development across sectors such as finance, supply chain, and public services.
image: https://www.chromaway.com/assets/images/seo/og-cover.png
layout: provider
modified: '2026-10-08'
name: ChromaWay
nav: Providers
network: true
overview: 'ChromaWay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Web3, Platform, Consulting, and Ventures.


  ChromaWay''s developer surface includes engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chromaway/chromaway-2026-11-03T124118.png
security:
- kind: domain-security
  name: ChromaWay Domain Security
  slug: chromaway-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ChromaWay Vulnerability Disclosure
  slug: chromaway-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chromaway
tags:
- Blockchain
- Web3
- Platform
- Consulting
- Ventures
- Artificial Intelligence
website: https://chromaway.com/
---
