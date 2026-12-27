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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Purchase a written legal consultation or a 45‑minute consultation via the Legal Fournier API.
  name: Legal Fournier Agent Commerce API
  slug: legal-fournier-agent-commerce-api
- baseURL: https://legalfournier.com
  baseurl_source: declared
  description: Purchase a written legal consultation or a 45-minute consultation from Legal Fournier. Submitting or paying does not create an attorney-client relationship. Professional services begin only after Lega
  name: Legal Fournier Agent Commerce API API
  slug: legal-fournier-agent-commerce-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/legalfournier-com/rules/legalfournier-com-rules.yml
  title: ''
  type: Spectral
  url: rules/legalfournier-com-rules.yml
- group: design
  href: https://artifacts.apis.io/legalfournier-com/json-ld/legalfournier-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/legalfournier-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/legalfournier-com/vocabulary/legalfournier-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/legalfournier-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/legalfournier-com/data-model/legalfournier-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/legalfournier-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/legalfournier-com/conventions/legalfournier-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/legalfournier-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/legalfournier-com/conventions/legalfournier-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/legalfournier-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/legalfournier-com/errors/legalfournier-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/legalfournier-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/legalfournier-com/conformance/legalfournier-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/legalfournier-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/legalfournier-com/llms/legalfournier-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legalfournier-com-llms.txt
- group: other
  href: https://artifacts.apis.io/legalfournier-com/a2a/legalfournier-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/legalfournier-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/legalfournier-com/well-known/legalfournier-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/legalfournier-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/legalfournier-com/hosts/legalfournier-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/legalfournier-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/legalfournier-com/vendors/legalfournier-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/legalfournier-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/legalfournier-com/security/legalfournier-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legalfournier-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://legalfournier.com/
- group: company
  title: ''
  type: Blog
  url: https://legalfournier.com/en/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legalfournier.com/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legalfournier.com/en/terms/
- group: operate
  title: ''
  type: Contact
  url: https://legalfournier.com/en/contact/
- group: other
  title: ''
  type: Services
  url: https://legalfournier.com/en/services/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://legalfournier.com/.well-known/agent-skills/index.json
created: '2026-11-15'
description: Legal Fournier is a Spanish law firm offering immigration, tax, property and business advisory services to international clients. They assist with visas, residency permits, citizenship, company formation, tax planning and real‑estate transactions, providing coordinated legal support across multiple jurisdictions.
json_schemas:
- name: Availability
  property_count: 7
  slug: legalfournier-com-availability
- name: CallQuoteInput
  property_count: 5
  slug: legalfournier-com-call-quote-input
- name: EmailQuoteInput
  property_count: 5
  slug: legalfournier-com-email-quote-input
- name: Order
  property_count: 2
  slug: legalfournier-com-order
- name: PaidResult
  property_count: 9
  slug: legalfournier-com-paid-result
- name: Quote
  property_count: 10
  slug: legalfournier-com-quote
jsonld:
- class_count: 8
  name: Legalfournier Com Context
  property_count: 34
  slug: legalfournier-com-context
layout: provider
modified: '2026-11-15'
name: Legal Fournier
nav: Providers
network: true
overview: 'Legal Fournier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent Commerce API API, and 1 more. Tagged areas include Legal Services, Immigration, Tax, Real Estate, and Business Advisory.


  The Legal Fournier catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Legal Fournier''s developer surface includes engineering blog and 20 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Legal Fournier API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: legalfournier-com-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 8.6
    discoverability: 80.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Legal Fournier Domain Security
  slug: legalfournier-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: legalfournier-com
tags:
- Legal Services
- Immigration
- Tax
- Real Estate
- Business Advisory
- Spain
website: https://legalfournier.com/
---
