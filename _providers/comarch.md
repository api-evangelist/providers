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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Comarch Portal API documentation.
  name: Comarch Portal API
  slug: comarch-portal-api
- baseURL: https://www.comarch.com/
  baseurl_source: spec
  description: The Global API from Comarch — 1 operation(s) for global.
  name: Comarch Global API
  slug: comarch-global-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/comarch/rules/comarch-rules.yml
  title: ''
  type: Spectral
  url: rules/comarch-rules.yml
- group: agent
  href: https://artifacts.apis.io/comarch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/comarch/changelog/comarch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comarch-changelog.yml
- group: design
  href: https://artifacts.apis.io/comarch/conformance/comarch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comarch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/comarch/llms/comarch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comarch-llms.txt
- group: other
  href: https://artifacts.apis.io/comarch/hosts/comarch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comarch-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.comarch.com/trade-and-services/ict/knowledge/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.comarch.com/esef/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.comarch.com/press-center/news/
- group: company
  title: ''
  type: Blog
  url: https://blog.comarch.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.comarch.com/trade-and-services/data-management/clients-success-stories/comprehensive-edi-project-with-e-invoicing-and-a-self-onboarding-platform/
- group: docs
  title: ''
  type: Documentation
  url: https://help.comarch.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/comarch
- group: auth
  href: https://artifacts.apis.io/comarch/security/comarch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comarch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comarch/security/comarch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comarch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.comarch.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/comarch/git-byline
created: '2026-10-13'
description: Comarch is a global IT solutions provider offering a wide range of services including enterprise software, cloud solutions, and digital transformation tools. Founded in 1991 in Poland, Comarch serves customers across various industries such as telecommunications, finance, healthcare, and public sector. The company focuses on delivering innovative technologies, data analytics, and customer relationship management platforms to help businesses improve efficiency and drive growth. With a presence in over 30 countries, Comarch continues to expand its portfolio of products and services, emphasizing security, scalability, and integration capabilities for modern enterprises.
image: https://www.comarch.com/dist/img/portal/Comarch_Globabl_IT.png
layout: provider
modified: '2026-10-13'
name: Comarch
nav: Providers
network: true
overview: 'Comarch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Global API, and 1 more. Tagged areas include Company, IT, Software, Cloud, and Enterprise.


  The Comarch catalog on APIs.io includes 1 Spectral governance ruleset.


  Comarch''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Comarch API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: comarch-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 32.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.01
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 31.8
    contract_quality: 44.0
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 33.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/comarch/comarch-2026-11-03T124911.png
security:
- kind: domain-security
  name: Comarch Domain Security
  slug: comarch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Comarch Vulnerability Disclosure
  slug: comarch-vulnerability-disclosure
  summary_line: no policy recorded
slug: comarch
tags:
- Company
- IT
- Software
- Cloud
- Enterprise
- Global
website: https://www.comarch.com
---
