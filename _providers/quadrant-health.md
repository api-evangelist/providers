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
- group: design
  href: https://artifacts.apis.io/quadrant-health/conformance/quadrant-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quadrant-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quadrant-health/well-known/quadrant-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quadrant-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/quadrant-health/hosts/quadrant-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quadrant-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/quadrant-health/integrations/quadrant-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quadrant-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quadrant-health/vendors/quadrant-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quadrant-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quadrant-health/security/quadrant-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quadrant-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quadrant.health
- group: company
  title: ''
  type: Blog
  url: https://blog.quadrant.health/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.quadrant.health/rss/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quadrant.health/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quadrant.health/terms
- group: start
  title: ''
  type: Login
  url: https://app.quadrant.health/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Quadrant-Health
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quadrant-health/
- group: other
  title: ''
  type: X
  url: https://x.com/quadranthealth
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.termly.io/dsar/b841e4c0-28e7-4b64-8ee1-515ab52070c5
coverage:
  checked: '2026-12-23'
  detail: quadrant.health is a sales site for an AI front-desk and scribe product (demo booking, customer login at app.quadrant.health) with no developer docs, API reference or published contract; its backend api.quadrant.health answers only a health check and an OpenID configuration for a Veradigm EHR OAuth integration, neither documented for outside developers.
  evidence:
  - status: 200
    url: https://quadrant.health/
  - status: 200
    url: https://api.quadrant.health/
  - status: 200
    url: https://quadrant.health/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Quadrant Health (Quadrant Technologies, Inc., San Francisco) builds voice and agentic AI agents for healthcare operations: an AI front desk that answers patient calls and texts in 20+ languages, books and reschedules appointments, takes intake, refills and insurance details, runs proactive care-gap and adherence outreach, and an ambient scribe that drafts notes, all writing back inside EHRs such as Epic, athenahealth, eClinicalWorks, Medent and Cerner. It serves health systems and practices, payers (Stars, HEDIS, risk adjustment) and pharma / med-device patient programs. Y Combinator backed. No public developer API or documentation is published.'
layout: provider
modified: '2026-12-23'
name: Quadrant Health
nav: Providers
network: true
overview: 'Quadrant Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Voice AI, and AI Agents.


  Quadrant Health''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 12.1
      score: 17.9
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quadrant Health Domain Security
  slug: quadrant-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quadrant-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Voice AI
- AI Agents
- Electronic Health Records
- Patient Engagement
- Medical Scribe
website: https://quadrant.health
---
