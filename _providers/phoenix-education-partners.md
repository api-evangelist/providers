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
  href: https://artifacts.apis.io/phoenix-education-partners/hosts/phoenix-education-partners-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phoenix-education-partners-hosts.yml
- group: other
  href: https://artifacts.apis.io/phoenix-education-partners/vendors/phoenix-education-partners-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phoenix-education-partners-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://phoenixeducationpartners.com/about/leadership/default.aspx
- group: auth
  href: https://artifacts.apis.io/phoenix-education-partners/security/phoenix-education-partners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phoenix-education-partners-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phoenixeducationpartners.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phoenixeducationpartners.com/privacy-policy/default.aspx
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://phoenixeducationpartners.com/terms-of-use/default.aspx
- group: docs
  title: ''
  type: Documentation
  url: https://phoenixeducationpartners.com/overview/default.aspx
- group: company
  title: ''
  type: InvestorRelations
  url: https://phoenixeducationpartners.com/investor-relations/default.aspx
coverage:
  checked: '2026-12-19'
  detail: No API documentation or spec discovered on the provider's domain.
  evidence:
  - status: failed
    url: https://api.phoenixeducationpartners.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-18'
description: Phoenix Education Partners, Inc. is the parent company of University of Phoenix, Inc., a pioneer in online education. The company provides education for working adults, offering a range of degree programs and professional development resources. It maintains investor relations, financial reports, governance information, and a comprehensive set of corporate resources for stakeholders. The website hosts investor relations, stock information, and corporate governance details, reflecting its role as a major player in the higher education sector.
layout: provider
modified: '2026-12-18'
name: Phoenix Education Partners
nav: Providers
network: true
overview: 'Phoenix Education Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Higher Education, Investor Relations, and E-Learning.


  Phoenix Education Partners'' developer surface includes documentation and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 9.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phoenix Education Partners Domain Security
  slug: phoenix-education-partners-domain-security
  summary_line: TLSv1.3 · HSTS
slug: phoenix-education-partners
tags:
- Company
- Education
- Higher Education
- Investor Relations
- E-Learning
- Corporate
website: https://phoenixeducationpartners.com/
---
