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
    agent_skills: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.incluyeme.com
- group: company
  title: ''
  type: Blog
  url: https://www.incluyeme.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.incluyeme.com/contactanos/
- group: company
  title: ''
  type: About
  url: https://www.incluyeme.com/equipo/
- group: start
  title: ''
  type: SignUp
  url: https://www.incluyeme.com/busco-trabajo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.incluyeme.com/terminos-y-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.incluyeme.com/politica-de-privacidad/
- group: other
  title: ''
  type: Accessibility
  url: https://www.incluyeme.com/lineamientos-de-accesibilidad/
- group: agent
  href: https://artifacts.apis.io/incluyeme/llms/incluyeme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incluyeme-llms.txt
- group: auth
  href: https://artifacts.apis.io/incluyeme/security/incluyeme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incluyeme-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/incluyeme/terms/incluyeme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/incluyeme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/incluyeme/privacy/incluyeme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/incluyeme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/incluyeme/eligibility/incluyeme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/incluyeme-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/incluyeme/data-license/incluyeme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/incluyeme-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.incluyeme.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.incluyeme.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://incluyeme.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://incluyeme.com/.well-known/skills/index.json
created: '2026-07-17'
description: Incluyeme.com is a Latin American social enterprise, founded in 2013 by Gabriel Marcolongo, working toward the social and labor inclusion of people with disabilities. Its online platform connects candidates with disabilities to inclusive employers, offering job listings, virtual training courses, scholarships, and mentorship for individuals, alongside inclusive-hiring consulting, talent sourcing, staff training, and physical/web accessibility evaluation for companies. Operating across roughly a dozen countries in Latin America (Argentina, Chile, Peru, Colombia, Mexico, Uruguay, Paraguay and more), it has registered hundreds of thousands of people with disabilities and placed thousands into roles with 100+ corporate clients. Surfaced as a 500 Global portfolio company and profiled in the API Evangelist network; it publishes no public developer API.
image: https://www.incluyeme.com/wp-content/uploads/2020/12/logo-dec2.png
layout: provider
modified: '2026-07-19'
name: Incluyeme
nav: Providers
network: true
overview: 'Incluyeme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Disability Inclusion, Employment, Recruiting, and Job Board.


  Incluyeme''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 16.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incluyeme/incluyeme-2026-07-25T222229.png
security:
- kind: domain-security
  name: Incluyeme Domain Security
  slug: incluyeme-domain-security
  summary_line: TLSv1.3 · DMARC
slug: incluyeme
tags:
- Company
- Disability Inclusion
- Employment
- Recruiting
- Job Board
- Human Resources
- Accessibility
- Diversity Equity and Inclusion
- Social Enterprise
- Latin America
- Training
website: https://www.incluyeme.com
---
