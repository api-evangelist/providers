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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gatewatcher/llms/gatewatcher-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gatewatcher-llms.txt
- group: agent
  href: https://artifacts.apis.io/gatewatcher/well-known/gatewatcher-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gatewatcher-well-known.yml
- group: other
  href: https://artifacts.apis.io/gatewatcher/hosts/gatewatcher-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gatewatcher-hosts.yml
- group: other
  href: https://artifacts.apis.io/gatewatcher/vendors/gatewatcher-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gatewatcher-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gatewatcher.com/mentions-legales/
- group: operate
  title: ''
  type: Support
  url: https://support.gatewatcher.com/otrs/customer.pl
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gatewatcher.com/en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.gatewatcher.com/press/gatewatcher-et-devensys-renforcent-leur-partenariat-strategique-en-y-associant-adista-pour-elever-le-niveau-de-cybersecurite-des-organisations/
- group: auth
  href: https://artifacts.apis.io/gatewatcher/security/gatewatcher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatewatcher-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gatewatcher.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://info.gatewatcher.com/mcp
  - status: 200
    url: https://www.gatewatcher.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Gatewatcher provides a Network Detection and Response (NDR) platform delivering advanced threat detection, visibility, and response capabilities. Recognized in Gartner Magic Quadrant and Market Guide, the company offers products such as Decision Center, SafeMail, Deep Visibility, and TAP, serving global enterprises with a network of partners and compliance certifications. It emphasizes innovation, regulatory compliance, and a strong cybersecurity research lab.
image: https://www.gatewatcher.com/wp-content/uploads/2026/11/GW_Logotype_RED_RVB_EXE.png
layout: provider
modified: '2026-12-02'
name: Gatewatcher
nav: Providers
network: true
overview: 'Gatewatcher is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Network-Detection, Cybersecurity, Enterprise, and Network Detection and Response.


  Gatewatcher''s developer surface includes support and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gatewatcher/gatewatcher-2026-12-08T211433.png
security:
- kind: domain-security
  name: Gatewatcher Domain Security
  slug: gatewatcher-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gatewatcher
tags:
- Security
- Network-Detection
- Cybersecurity
- Enterprise
- Network Detection and Response
website: https://www.gatewatcher.com/
---
