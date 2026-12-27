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
  href: https://artifacts.apis.io/labviva/hosts/labviva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labviva-hosts.yml
- group: other
  href: https://artifacts.apis.io/labviva/vendors/labviva-vendors.yml
  title: ''
  type: Vendors
  url: vendors/labviva-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.labviva.com/
- group: company
  title: ''
  type: Newsroom
  url: https://labviva.com/news
- group: auth
  href: https://artifacts.apis.io/labviva/security/labviva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labviva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://labviva.com
- group: operate
  title: ''
  type: Support
  url: https://labviva.com/contact
- group: company
  title: ''
  type: Blog
  url: https://labviva.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://labviva.com/terms-and-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://labviva.com/data-protection-agreement
coverage:
  checked: '2026-12-05'
  detail: Labviva's documentation pages are plain HTML without machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://labviva.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Labviva provides a life‑sciences purchasing and inventory platform that streamlines procurement for researchers, labs, and suppliers. The cloud‑based solution offers a catalog of scientific products, automated order workflows, inventory management, analytics dashboards, and integration with suppliers and ERP systems. Labviva aims to accelerate research by reducing administrative overhead, improving spend visibility, and enabling AI‑driven recommendations for smarter purchasing decisions. The platform serves academic institutions, biotech firms, and pharmaceutical companies worldwide.
image: https://cdn.prod.website-files.com/670d5c617b0328a16367285f/67927cdb6df63130a019c496_labviva-og-image%201.png
layout: provider
modified: '2026-12-05'
name: Labviva
nav: Providers
network: true
overview: 'Labviva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Procurement, Inventory, and Artificial Intelligence.


  Labviva''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Labviva Domain Security
  slug: labviva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: labviva
tags:
- Company
- Life Sciences
- Procurement
- Inventory
- Artificial Intelligence
website: https://labviva.com
---
