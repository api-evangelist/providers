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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vizzia/plans/vizzia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vizzia-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vizzia/conformance/vizzia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vizzia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vizzia/llms/vizzia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vizzia-llms.txt
- group: other
  href: https://artifacts.apis.io/vizzia/hosts/vizzia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vizzia-hosts.yml
- group: other
  href: https://artifacts.apis.io/vizzia/vendors/vizzia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vizzia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vizzia/security/vizzia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vizzia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vizzia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vizzia.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.vizzia.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vizzia.com/politique-de-confidentialite
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.vizzia.com/mentions-legales
- group: auth
  title: ''
  type: Compliance
  url: https://www.vizzia.com/rgpd-conformite
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vizziafr/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/vizzia
created: '2026-12-24'
description: Vizzia is a Paris-based French company (RCS Evry 899 832 901) that partners with local authorities on public cleanliness and safety. It designs mobile, legally compliant devices for municipalities, including AI-assisted sensors that detect illegal waste dumping (dépôts sauvages) and 4G/5G mobile video-protection cameras, together with dedicated legal support for issuing administrative fines and GDPR compliance guidance. No public developer API or documentation is advertised on its website.
image: https://cdn.prod.website-files.com/685396cd228249e409b50403/68ca74c55580f7f11af1e2ca_open-graph-fr.jpg
layout: provider
modified: '2026-12-24'
name: Vizzia
nav: Providers
network: true
overview: 'Vizzia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart City, Public Safety, Video Surveillance, and Waste Management.


  Vizzia''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Vizzia Plans Pricing
  plan_count: 5
  slug: vizzia-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Vizzia Rate Limits
  slug: vizzia-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 13.3
      score: 14.1
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vizzia Domain Security
  slug: vizzia-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vizzia
tags:
- Company
- Smart City
- Public Safety
- Video Surveillance
- Waste Management
- Local Government
- GovTech
- France
website: https://www.vizzia.com/
---
