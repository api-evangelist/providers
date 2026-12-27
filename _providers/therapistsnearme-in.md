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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 2.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/therapistsnearme-in/llms/therapistsnearme-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/therapistsnearme-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/therapistsnearme-in/mcp/therapistsnearme-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/therapistsnearme-in-mcp.yml
- group: other
  href: https://artifacts.apis.io/therapistsnearme-in/hosts/therapistsnearme-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/therapistsnearme-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/therapistsnearme-in/vendors/therapistsnearme-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/therapistsnearme-in-vendors.yml
- group: auth
  href: https://artifacts.apis.io/therapistsnearme-in/security/therapistsnearme-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/therapistsnearme-in-domain-security.yml
- group: other
  href: https://artifacts.apis.io/therapistsnearme-in/security/therapistsnearme-in-domain-security.yml
  title: ''
  type: x-coverage
  url: security/therapistsnearme-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://therapistsnearme.in/
- group: docs
  title: ''
  type: Documentation
  url: https://therapistsnearme.in/guides
- group: docs
  title: ''
  type: APIReference
  url: https://therapistsnearme.in/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://therapistsnearme.in/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://therapistsnearme.in/terms
- group: operate
  title: ''
  type: Support
  url: https://therapistsnearme.in/crisis-support
created: '2026-11-26'
description: TherapistsNearMe is an online directory that helps users in India find verified mental health professionals such as therapists, counselors, and psychologists. The platform categorizes therapists by city and specialization, offering detailed profiles, contact information, and verification badges to ensure credibility. It also provides resources on mental health topics, crisis support options, and guidance for both clients and therapists. By aggregating verified providers, TherapistsNearMe aims to improve access to quality mental health care across the country.
image: https://therapistsnearme.in/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.therapistsnearme.in.
  name: TherapistsNearMe MCP Server
  slug: therapistsnearme-in-mcp-yml
modified: '2026-11-26'
name: TherapistsNearMe
nav: Providers
network: true
overview: 'TherapistsNearMe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, Mental Health, Therapy, India, and Verified Professionals.


  TherapistsNearMe''s developer surface includes documentation, API reference, support, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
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
    developer_ergonomics: 20.9
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TherapistsNearMe Domain Security
  slug: therapistsnearme-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: therapistsnearme-in
tags:
- Directory
- Mental Health
- Therapy
- India
- Verified Professionals
website: https://therapistsnearme.in/
---
