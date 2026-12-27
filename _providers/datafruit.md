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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/datafruit/integrations/datafruit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datafruit-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/datafruit/well-known/datafruit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datafruit-well-known.yml
- group: other
  href: https://artifacts.apis.io/datafruit/hosts/datafruit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datafruit-hosts.yml
- group: other
  href: https://artifacts.apis.io/datafruit/vendors/datafruit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datafruit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/datafruit/security/datafruit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datafruit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datafruit.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.datafruit.ai/resources
- group: start
  title: ''
  type: Login
  url: https://app.datafruit.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.datafruit.ai/
- group: company
  title: ''
  type: Careers
  url: https://www.datafruit.ai/hiring
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datafruit.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datafruit.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/105789507/
- group: other
  title: ''
  type: X
  url: https://x.com/datafruit_ai
- group: other
  title: ''
  type: Email
  url: mailto:founders@datafruit.dev
created: '2026-12-15'
description: 'Datafruit (Datafruit, Inc., backed by Y Combinator) builds "the AI workspace for software implementations": a platform that helps system integrators and professional services teams organize discovery calls, requirements, risks, scope and handoff into a traceable system of record, generating epics, requirements and user stories so estimation improves and delivery teams stay aligned. Its public site lists a web application, a trust center and a resources blog; no public API documentation was found on its site.'
image: https://www.datafruit.ai/opengraph-image.png?opengraph-image.18a7de27.png
layout: provider
modified: '2026-12-15'
name: Datafruit
nav: Providers
network: true
overview: 'Datafruit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Professional Services, Software Implementation, and Requirements Management.


  Datafruit''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: Datafruit Plans Pricing
  plan_count: 0
  slug: datafruit-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Datafruit Rate Limits
  slug: datafruit-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Datafruit Domain Security
  slug: datafruit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: datafruit
tags:
- Company
- Artificial Intelligence
- Professional Services
- Software Implementation
- Requirements Management
- Project Scoping
- Y Combinator
website: https://www.datafruit.ai/
---
