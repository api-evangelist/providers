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
    markdown_negotiation: true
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
  score: 16.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Honor Education provides custom learning solutions and may expose APIs for integration, but no public machine‑readable API specification was found.
  name: Honor Education API
  slug: honor-education-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/honor-education/vendors/honor-education-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/honor-education-vendors.yml
- group: agent
  href: https://artifacts.apis.io/honor-education/well-known/honor-education-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honor-education-well-known.yml
- group: other
  href: https://artifacts.apis.io/honor-education/hosts/honor-education-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/honor-education-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.honor.educationterms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.honor.education/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.honor.education/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.honor.education/team
- group: company
  title: ''
  type: Blog
  url: https://www.honor.education/blog
- group: auth
  href: https://artifacts.apis.io/honor-education/security/honor-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honor-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.honor.education/
coverage:
  checked: '2026-12-04'
  detail: The provider's website and docs contain no public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.honor.education
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Honor Education provides custom learning solutions for organizations, combining expert faculty instruction with AI-driven technology to cultivate organizational judgment. Their services include curriculum design, AI‑supported practice, and integration with LTI‑compliant LMSs, aiming to improve corporate learning, culture, and decision‑making.
image: https://framerusercontent.com/assets/YAe8JTf5pyn2pqS46wxNFML5Ww.png
layout: provider
modified: '2026-12-03'
name: Honor Education
nav: Providers
network: true
overview: 'Honor Education is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Learning, Curriculum Design, Organizational Judgment, Compliance, and AI Coaching.


  Honor Education''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honor-education/honor-education-2026-12-08T215009.png
security:
- kind: domain-security
  name: Honor Education Domain Security
  slug: honor-education-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: honor-education
tags:
- Learning
- Curriculum Design
- Organizational Judgment
- Compliance
- AI Coaching
website: https://www.honor.education/
---
