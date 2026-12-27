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
- group: other
  href: https://artifacts.apis.io/urotronic/hosts/urotronic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/urotronic-hosts.yml
- group: other
  href: https://artifacts.apis.io/urotronic/vendors/urotronic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/urotronic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/urotronic/security/urotronic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urotronic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urotronic.com/
- group: operate
  title: ''
  type: Support
  url: https://www.laborie.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laborie.com/privacy-policy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/OptilumeDCB
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/optilume/
coverage:
  checked: '2026-12-24'
  detail: urotronic.com is a WordPress marketing site for the Optilume drug-coated balloon (Urotronic is now part of Laborie); its homepage links no developer portal, docs or API, and contract discovery on urotronic.com, www.laborie.com, api.urotronic.com and api.laborie.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://urotronic.com/
  - status: 200
    url: https://www.laborie.com/blog/2023/10/27/laborie-medical-technologies-acquires-urotronic/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Urotronic, Inc. is a medical device company based in Plymouth, Minnesota, focused on developing drug-coated balloons for interventional urology. Its Optilume drug-coated balloon is used to treat urethral strictures and benign prostatic hyperplasia (BPH), aiming to deliver sustained patency and long-term relief. Urotronic is now part of Laborie Medical Technologies, which acquired the company in 2023. No public developer API is published on its site. Originally surfaced via the API Evangelist harvest backlog (source: secondary-market listing on Nasdaq Private Market).'
image: https://urotronic.com/wp-content/uploads/2023/05/urotronic_logo.png
layout: provider
modified: '2026-12-24'
name: Urotronic
nav: Providers
network: true
overview: 'Urotronic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Urology, Drug-Coated Balloons, and Healthcare.


  Urotronic''s developer surface includes support and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Urotronic Domain Security
  slug: urotronic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: urotronic
tags:
- Company
- Medical Devices
- Urology
- Drug-Coated Balloons
- Healthcare
- Laborie
website: https://urotronic.com/
---
