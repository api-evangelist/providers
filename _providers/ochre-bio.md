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
  href: https://artifacts.apis.io/ochre-bio/hosts/ochre-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ochre-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/ochre-bio/vendors/ochre-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ochre-bio-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.ochre-bio.com/
- group: auth
  href: https://artifacts.apis.io/ochre-bio/security/ochre-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ochre-bio-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ochre-bio.com/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ochre-bio.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ochre-bio.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ochre-bio.com/feed/
- group: company
  title: ''
  type: Careers
  url: https://www.ochre-bio.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ochre-bio
coverage:
  checked: '2026-12-23'
  detail: Ochre Bio is an Oxford RNA-therapeutics biotech whose WordPress site (homepage, careers, news, privacy policy) carries no developer docs, API reference or contract, its header Login link is a dead "#" anchor, and the Obelix Software named in its privacy policy has no public documentation.
  evidence:
  - status: 200
    url: https://www.ochre-bio.com/
  - status: 200
    url: https://www.ochre-bio.com/privacy-policy/
  - status: 404
    url: https://www.ochre-bio.com/llms.txt
  - status: 404
    url: https://www.ochre-bio.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ochre Bio is an Oxford, UK biotechnology company (Ochre Bio Limited, with offices in Taipei and New York) developing RNA therapies for chronic liver disease, built on human liver data, perfused donor-liver models and AI-driven target discovery, with research partnerships including GSK and Boehringer Ingelheim. It publishes no public developer API; its privacy policy references an Obelix Software service with no public documentation. Backed by Y Combinator.
image: https://www.ochre-bio.com/wp-content/uploads/2022/03/cropped-Group-4-192x192.png
layout: provider
modified: '2026-12-23'
name: Ochre Bio
nav: Providers
network: true
overview: Ochre Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Drug Discovery, and RNA Therapeutics.
random_paper: 8
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ochre Bio Domain Security
  slug: ochre-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ochre-bio
tags:
- Company
- Biotechnology
- Life Sciences
- Drug Discovery
- RNA Therapeutics
- Liver Disease
- Healthcare
website: https://www.ochre-bio.com/
---
