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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.redica.com/
- group: agent
  href: https://artifacts.apis.io/redica-systems/well-known/redica-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redica-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/redica-systems/hosts/redica-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redica-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/redica-systems/vendors/redica-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redica-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redica.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redica.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redica.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.redica.com/
- group: company
  title: ''
  type: Blog
  url: https://www.redica.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/redica-systems/security/redica-systems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/redica-systems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/redica-systems/security/redica-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redica-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redica.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.redica.com/platform/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.redica.com/platform/api
coverage:
  checked: '2026-12-24'
  detail: OpenAPI spec not found at https://api.redica.com/openapi.json (no response)
  evidence:
  - status: null
    url: https://api.redica.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Redica Systems provides quality and regulatory intelligence solutions for pharmaceutical, medtech, cosmetics, supplements, food, and financial services industries. Their platform offers real-time, scalable API access to global regulatory change data, inspection focus insights, site and supplier risk evaluation, and post‑market safety signal detection, enabling companies to act proactively on compliance and quality challenges.
image: https://cdn.prod.website-files.com/6945448ea08c892f30587ed0/6985a02431d0adec6e54d2b6_open-graph-image%20(1).jpg
layout: provider
modified: '2026-12-20'
name: Redica Systems
nav: Providers
network: true
overview: 'Redica Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quality, Regulatory, and Intelligence.


  Redica Systems'' developer surface includes engineering blog, documentation, API reference, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 17.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 39.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redica Systems Domain Security
  slug: redica-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Redica Systems Trust Center
  slug: redica-systems-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: redica-systems
tags:
- Company
- Quality
- Regulatory
- Intelligence
website: https://redica.com
---
