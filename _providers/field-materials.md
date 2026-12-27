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
- group: agent
  href: https://artifacts.apis.io/field-materials/well-known/field-materials-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/field-materials-well-known.yml
- group: other
  href: https://artifacts.apis.io/field-materials/hosts/field-materials-hosts.yml
  title: ''
  type: Hosts
  url: hosts/field-materials-hosts.yml
- group: other
  href: https://artifacts.apis.io/field-materials/vendors/field-materials-vendors.yml
  title: ''
  type: Vendors
  url: vendors/field-materials-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fieldmaterials.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fieldmaterials.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fieldmaterials.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fieldmaterials.com/blog/pricing-intelligence-radar-construction-material-prices
- group: company
  title: ''
  type: Blog
  url: https://www.fieldmaterials.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FieldMaterials
- group: auth
  href: https://artifacts.apis.io/field-materials/security/field-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/field-materials-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fieldmaterials.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://security.fieldmaterials.com/api/mcp
  - status: 200
    url: https://www.fieldmaterials.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Field Materials AI provides construction procurement software that manages quotes, purchase orders, delivery records, accounts‑payable automation, inventory, prefabrication, expense tracking and pricing intelligence. The platform serves mechanical, electrical, framing, drywall, civil, concrete, insulation, fireproofing, masonry and general contractors, as well as material suppliers in North America. It integrates with construction ERP systems such as Procore, Sage, Viewpoint and QuickBooks.
image: https://cdn.prod.website-files.com/64b15882d212c06c7bf09feb/69cdba6def66b2fd777df82a_Field%20Materials%20AI%20splash%20image.jpg
layout: provider
modified: '2026-12-01'
name: Field Materials
nav: Providers
network: true
overview: 'Field Materials is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction Procurement, Material Management, AI Agents, Trade Contractors, and ERP Integration.


  Field Materials'' developer surface includes pricing, engineering blog, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Field Materials Domain Security
  slug: field-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: field-materials
tags:
- Construction Procurement
- Material Management
- AI Agents
- Trade Contractors
- ERP Integration
- Purchase Order Automation
website: https://www.fieldmaterials.com/
---
