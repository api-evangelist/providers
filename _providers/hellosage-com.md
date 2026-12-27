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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hellosage-com/hosts/hellosage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hellosage-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/hellosage-com/integrations/hellosage-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hellosage-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hellosage-com/vendors/hellosage-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hellosage-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hellosage-com/security/hellosage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hellosage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sagehealth.com/
- group: company
  title: ''
  type: About
  url: https://www.sagehealth.com/company/about
- group: other
  title: ''
  type: Leadership
  url: https://www.sagehealth.com/company/team
- group: company
  title: ''
  type: Blog
  url: https://www.sagehealth.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.sagehealth.com/company/connect-with-us
- group: company
  title: ''
  type: Careers
  url: https://www.sagehealth.com/company/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sagehealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sagehealth.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sagehealthnyc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Sagehealth-nyc
created: '2026-12-16'
description: Sage (Sage Health) is a New York-based senior living technology company whose platform connects resident care, staffing and operational insights for senior living communities. Its capabilities include AI-powered fall detection and fall management, nurse call, wander management, caregiver tasking, a care app for staff, and analytics dashboards for operators, owners, clinicians and IT/facilities teams. The company was co-founded by CEO Raj Mehra and CPO Ellen Johnston and is backed by IVP, Maveron and Goldman Sachs. Its former hellosage.com domain now redirects to sagehealth.com. No public developer API or documentation was found on its site.
image: https://cdn.prod.website-files.com/692da466fc89d921c03113f3/692da466fc89d921c03116ee_open-graph-image.png
layout: provider
modified: '2026-12-16'
name: Sage
nav: Providers
network: true
overview: 'Sage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Senior Living, Healthcare, Fall Detection, and Nurse Call.


  Sage''s developer surface includes engineering blog, YouTube channel, and 12 more developer resources.'
plans:
- name: Sage Plans Pricing
  plan_count: 0
  slug: hellosage-com-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 12.1
      score: 7.7
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sage Domain Security
  slug: hellosage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hellosage-com
tags:
- Company
- Senior Living
- Healthcare
- Fall Detection
- Nurse Call
- Elder Care
- Care Management
- Artificial Intelligence
website: https://www.sagehealth.com/
---
