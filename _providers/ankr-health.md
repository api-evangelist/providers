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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ankr-health/plans/ankr-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ankr-health-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ankr-health/security/ankr-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ankr-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/ankr-health/hosts/ankr-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ankr-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/ankr-health/integrations/ankr-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ankr-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ankr-health/vendors/ankr-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ankr-health-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://ankr.us
- group: company
  title: ''
  type: Blog
  url: https://ankrhealth.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://ankr.us/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://ankrhealth.com/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://ankrhealth.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://ankr.us/support-desk/
- group: start
  title: ''
  type: Login
  url: https://mira.ankr.us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ankr.us/about-us/privacy-security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ankr.us/terms-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ankr-us
coverage:
  checked: '2026-12-09'
  detail: Ankr Health sells Ankr VCX AI medical staff that integrate into customers' EHRs (Athena, eClinicalWorks, Epic, Greenway), but its sites ankrhealth.com and ankr.us expose no API, developer docs, OpenAPI, llms.txt or MCP surface; the only app host, mira.ankr.us, is a customer login dashboard.
  evidence:
  - status: 200
    url: https://ankrhealth.com/
  - status: 404
    url: https://ankrhealth.com/openapi.json
  - status: 404
    url: https://ankrhealth.com/llms.txt
  - status: 404
    url: https://ankr.us/openapi.json
  - status: 404
    url: https://ankr.us/llms.txt
  - status: 200
    url: https://mira.ankr.us/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Ankr Health (Ankr Health Corp., doing business as Ankr Health; Y Combinator-backed, based in San Francisco and Houston) builds Ankr VCX, an AI workforce for medical practices: AI employees such as Mira (medical assistant), Frank (scheduler), Sol (scribe) and Gary (triage nurse) that answer patient calls, triage, schedule and document inside the practice''s EHR (Athena, eClinicalWorks, Epic, Greenway). It also runs the Ankr cancer education and side-effect support app for patients. Ankr Health publishes no public API or developer program.'
image: https://cgw.motopress.com/wp-content/uploads/2019/11/background-6.jpg
layout: provider
modified: '2026-12-09'
name: Ankr Health
nav: Providers
network: true
overview: 'Ankr Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, AI Agents, and Medical Practices.


  Ankr Health''s developer surface includes engineering blog, pricing, getting-started guide, support, and 11 more developer resources.'
plans:
- name: Ankr Health Plans Pricing
  plan_count: 3
  slug: ankr-health-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Ankr Health Rate Limits
  slug: ankr-health-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ankr Health Domain Security
  slug: ankr-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ankr-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- AI Agents
- Medical Practices
- EHR Integration
- Patient Engagement
- Oncology
website: https://ankr.us
---
