---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/haveitprinted-com/plans/haveitprinted-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haveitprinted-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://haveitprinted.com/privacy
- group: agent
  href: https://artifacts.apis.io/haveitprinted-com/llms/haveitprinted-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haveitprinted-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/haveitprinted-com/well-known/haveitprinted-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/haveitprinted-com-security.txt
- group: agent
  href: https://artifacts.apis.io/haveitprinted-com/well-known/haveitprinted-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haveitprinted-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/haveitprinted-com/hosts/haveitprinted-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haveitprinted-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/haveitprinted-com/vendors/haveitprinted-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/haveitprinted-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://haveitprinted.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haveitprinted.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://haveitprinted.com/pricing.html
- group: company
  title: ''
  type: Newsroom
  url: https://haveitprinted.com/news/have-it-printed-opens-online.html
- group: company
  title: ''
  type: Blog
  url: https://haveitprinted.com/blog/mail-documents-flat.html
- group: auth
  href: https://artifacts.apis.io/haveitprinted-com/security/haveitprinted-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/haveitprinted-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/haveitprinted-com/security/haveitprinted-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haveitprinted-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://haveitprinted.com/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: failed
    url: https://api.haveitprinted.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Upload a document and we’ll print it and mail it for you, postage included. A Print is $3, Certified Mail is $11, and flat & tracked starts at $15. Files are encrypted, deleted after 30‑90 days, and never used to train AI. We offer bulk mail merge, postcards, and international shipping options.
image: https://haveitprinted.com/images/og-card.jpg
layout: provider
modified: '2026-11-11'
name: Have It Printed
nav: Providers
network: true
overview: 'Have It Printed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Printing, Mail, Document Services, and E-Commerce.


  Have It Printed''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Have It Printed Plans Pricing
  plan_count: 1
  slug: haveitprinted-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 16.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haveitprinted-com/haveitprinted-com-2026-12-08T214000.png
security:
- kind: domain-security
  name: Have It Printed Domain Security
  slug: haveitprinted-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Have It Printed Vulnerability Disclosure
  slug: haveitprinted-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: haveitprinted-com
tags:
- Printing
- Mail
- Document Services
- E-Commerce
website: https://haveitprinted.com/
---
