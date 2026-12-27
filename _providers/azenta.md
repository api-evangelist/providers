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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/azenta/well-known/azenta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azenta-well-known.yml
- group: other
  href: https://artifacts.apis.io/azenta/hosts/azenta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azenta-hosts.yml
- group: other
  href: https://artifacts.apis.io/azenta/vendors/azenta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azenta-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.azenta.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.azenta.com/support/product-documentation/data-sheets
- group: start
  title: ''
  type: SignUp
  url: https://www.azenta.com/register-company
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.azenta.com/privacy-statement
- group: commercial
  title: ''
  type: Pricing
  url: https://www.azenta.com/pricing-other-inquiries
- group: company
  title: ''
  type: Blog
  url: https://www.azenta.com/blog
- group: auth
  href: https://artifacts.apis.io/azenta/security/azenta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azenta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://azenta.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://azenta.com/mcp
  - status: 200
    url: https://azenta.com
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Azenta Life Sciences provides advanced sample management, storage, and automation solutions for biobanking, clinical trials, and research laboratories. Their platform includes cryogenic freezers, LIMS, and cloud‑based data services, enabling scientists to preserve, track, and retrieve biological specimens with high efficiency and regulatory compliance. Azenta serves biotech, pharma, and academic institutions worldwide, offering scalable hardware and software to accelerate breakthroughs in life sciences.
image: https://www.azenta.com/wp-content/uploads/2024/11/Azenta.png
layout: provider
modified: '2026-12-10'
name: Azenta Life Sciences
nav: Providers
network: true
overview: 'Azenta Life Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Life Sciences, Sample Management, Biobanking, Cryogenic Storage, and LIMS.


  Azenta Life Sciences'' developer surface includes support, signup flow, pricing, engineering blog, and 7 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 12.1
      score: 14.0
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Azenta Life Sciences Domain Security
  slug: azenta-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: azenta
tags:
- Life Sciences
- Sample Management
- Biobanking
- Cryogenic Storage
- LIMS
- Company
website: https://azenta.com
---
