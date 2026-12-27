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
- group: design
  href: https://artifacts.apis.io/ubits/conformance/ubits-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubits-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ubits/llms/ubits-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubits-llms.txt
- group: other
  href: https://artifacts.apis.io/ubits/hosts/ubits-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ubits-hosts.yml
- group: build
  href: https://artifacts.apis.io/ubits/integrations/ubits-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ubits-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ubits/vendors/ubits-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ubits-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://ubits.com/team/ubits-content
- group: auth
  href: https://artifacts.apis.io/ubits/security/ubits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubits-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ubits.com/
- group: company
  title: ''
  type: Blog
  url: https://ubits.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ubits.com/terminos-y-condiciones-portal-web
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ubits.com/politica-privacidad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/ubitslearning/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ubits.com/politica-privacidad
coverage:
  checked: '2026-12-24'
  detail: 'UBITS publishes no API, developer portal or contract on ubits.com: its own integrations FAQ names HRIS/ATS connectors, says integration scope is set in a technical diagnosis and that bulk data loads use CSV files, and its llms.txt lists modules and links but no developer resources.'
  evidence:
  - status: 200
    url: https://ubits.com/faq/ubits-se-integra-con-otros-sistemas-de-recursos-humanos
  - status: 200
    url: https://ubits.com/faq/ubits-reemplaza-ats-o-se-integra
  - status: 200
    url: https://ubits.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: UBITS (UBITS LEARNING SOLUTIONS S.A.S.) is a Bogotá-founded, Y Combinator-backed B2B human-resources platform for Latin American companies, combining corporate learning (LMS and a Spanish-language course catalog), recruiting, performance (360 evaluations, OKRs, 9-box), surveys/climate and HR operations modules with Serena AI agents. It claims integrations with HRIS and ATS systems such as Workday, SAP SuccessFactors and BambooHR, but publishes no public API, developer portal or machine-readable contract.
image: https://cdn.prod.website-files.com/6255854a3f29166e78b0d067/66e454a4593b00dd787aa912_home.png
layout: provider
modified: '2026-12-24'
name: UBITS
nav: Providers
network: true
overview: 'UBITS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, LMS, Recruiting, and Performance Management.


  UBITS''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: UBITS Plans Pricing
  plan_count: 0
  slug: ubits-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 18.4
      score: 17.8
      weight: 0.15
    base: 11.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UBITS Domain Security
  slug: ubits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ubits
tags:
- Company
- Human Resources
- LMS
- Recruiting
- Performance Management
- Latin America
- Artificial Intelligence
website: https://ubits.com/
---
