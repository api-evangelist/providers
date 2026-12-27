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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/digistorm/well-known/digistorm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digistorm-well-known.yml
- group: other
  href: https://artifacts.apis.io/digistorm/hosts/digistorm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digistorm-hosts.yml
- group: other
  href: https://artifacts.apis.io/digistorm/vendors/digistorm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digistorm-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.digistorm.com/
- group: start
  title: ''
  type: Login
  url: https://app.digistorm.com/admin/login
- group: other
  title: ''
  type: Leadership
  url: https://insights.digistorm.com/en-au/insights/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/digistorm
- group: auth
  href: https://artifacts.apis.io/digistorm/security/digistorm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/digistorm-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/digistorm/security/digistorm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digistorm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://digistorm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.digistorm.com/au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.digistorm.com/au/
- group: operate
  title: ''
  type: Support
  url: https://www.digistorm.com/au/contact
- group: company
  title: ''
  type: Blog
  url: https://insights.digistorm.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digistorm.com/au/legal/website-privacy
created: '2026-11-15'
description: Digistorm provides school-focused software solutions, including custom websites, enrolment funnels, and mobile apps that help K‑12 institutions attract, engage, and retain families throughout the student lifecycle. Founded in 2011, the company has grown from launching Australia’s first school app to serving schools worldwide with integrated platforms that streamline communications, applications, and community engagement.
image: https://images.digistormhosting.com.au/eyJidWNrZXQiOiJkaWdpc3Rvcm0td2Vic2l0ZXMiLCJrZXkiOiJkaWdpc3Rvcm0td2Vic2l0ZVwvSG9tZS5wbmciLCJlZGl0cyI6eyJyZXNpemUiOnsiZml0IjoiY292ZXIiLCJwb3NpdGlvbiI6ImNlbnRlciIsIndpZHRoIjoxMjAwLCJoZWlnaHQiOjYzMH0sInF1YWxpdHkiOjg1fX0=
layout: provider
modified: '2026-11-15'
name: Digistorm
nav: Providers
network: true
overview: 'Digistorm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Software-as-a-Service, K-12, School Software, and Enrollment.


  Digistorm''s developer surface includes documentation, support, engineering blog, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 18.4
      score: 18.3
      weight: 0.15
    base: 17.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.68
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
    developer_ergonomics: 25.6
    discoverability: 50.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Digistorm Domain Security
  slug: digistorm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Digistorm Trust Center
  slug: digistorm-trust-center
  summary_line: trust center published
slug: digistorm
tags:
- Education
- Software-as-a-Service
- K-12
- School Software
- Enrollment
website: https://digistorm.com/
---
