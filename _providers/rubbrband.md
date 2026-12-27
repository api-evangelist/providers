---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rubbrband/llms/rubbrband-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rubbrband-llms.txt
- group: other
  href: https://artifacts.apis.io/rubbrband/hosts/rubbrband-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rubbrband-hosts.yml
- group: other
  href: https://artifacts.apis.io/rubbrband/vendors/rubbrband-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rubbrband-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.rubbrband.com/
- group: auth
  href: https://artifacts.apis.io/rubbrband/security/rubbrband-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubbrband-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rubbrband.com/writing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rubbrband.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rubbrband.com/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rubbrband
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rubbrband.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Rubbrband now sells AI-produced films as a creative agency; its site, sitemap and llms.txt document no API, and the only developer artifact is a 2023 PyPI image-eval client whose backend (api.rubbrband.com) answers "healthy" at its root and 401 at /mcp with no public documentation.
  evidence:
  - status: 200
    url: https://www.rubbrband.com/llms.txt
  - status: 200
    url: https://www.rubbrband.com/sitemap.xml
  - status: 200
    url: https://api.rubbrband.com/
  - status: 401
    url: https://api.rubbrband.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rubbrband is a Y Combinator-backed AI creative agency with its own generation software stack. It writes concepts, directs visuals and renders full campaigns (launch trailers, product hero spots, recruitment films, investor material and social edits) through proprietary AI workflows that keep style, characters and story consistent. It earlier published a Python client for evaluating Stable Diffusion images, but its current site documents no public API or developer program.
image: https://static.rubbrband.com/logo/long-logo.webp
layout: provider
modified: '2026-12-23'
name: Rubbrband
nav: Providers
network: true
overview: 'Rubbrband is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Creative, Fintech, Health, and Sports.


  Rubbrband''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Rubbrband Plans Pricing
  plan_count: 0
  slug: rubbrband-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Rubbrband Rate Limits
  slug: rubbrband-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 9.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rubbrband Domain Security
  slug: rubbrband-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rubbrband
tags:
- AI Creative
- Fintech
- Health
- Sports
website: https://www.rubbrband.com/
---
