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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CitedBy Agentic Access
  operation_count: 1
  slug: citedby-eu-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://citedby.eu
  baseurl_source: declared
  description: The AI access API from CitedBy — 1 operation(s) for ai access.
  name: CitedBy AI access API
  slug: citedby-eu-ai-access-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/citedby-eu/agentic-access/citedby-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citedby-eu-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/citedby-eu/plans/citedby-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citedby-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/citedby-eu/rules/citedby-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/citedby-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/citedby-eu/json-ld/citedby-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citedby-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/citedby-eu/vocabulary/citedby-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citedby-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/citedby-eu/data-model/citedby-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citedby-eu-data-model.yml
- group: auth
  href: https://artifacts.apis.io/citedby-eu/security/citedby-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/citedby-eu-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/citedby-eu/errors/citedby-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citedby-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/citedby-eu/conformance/citedby-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citedby-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citedby-eu/llms/citedby-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citedby-eu-llms.txt
- group: auth
  href: https://artifacts.apis.io/citedby-eu/well-known/citedby-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citedby-eu-security.txt
- group: agent
  href: https://artifacts.apis.io/citedby-eu/well-known/citedby-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citedby-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/citedby-eu/hosts/citedby-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citedby-eu-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://citedby.eu/blog
- group: auth
  href: https://artifacts.apis.io/citedby-eu/security/citedby-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citedby-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/citedby-eu/security/citedby-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citedby-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citedby.eu
- group: docs
  title: ''
  type: Documentation
  url: https://citedby.eu/ai-access-api
- group: commercial
  title: ''
  type: Pricing
  url: https://citedby.eu/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citedby.eu/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citedby.eu/privacy
- group: operate
  title: ''
  type: Contact
  url: https://citedby.eu/contact
created: '2026-11-22'
description: CitedBy provides website audits focused on AI search accessibility. Users submit a URL and the service crawls the site, checking if AI crawlers like GPTBot can read the content, identifying issues with llms.txt, structured data, titles, headings, and internal links. It offers fixes, reports, and scheduled re‑crawls, with plans ranging from free checks to paid agency subscriptions.
image: https://citedby.eu/og-v2.png
json_schemas:
- name: AiAccess
  property_count: 10
  slug: citedby-eu-ai-access
jsonld:
- class_count: 2
  name: Citedby Eu Context
  property_count: 11
  slug: citedby-eu-context
layout: provider
modified: '2026-11-22'
name: CitedBy
nav: Providers
network: true
overview: 'CitedBy publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: AI access API. Tagged areas include Company, Artificial Intelligence, SEO, Website Audit, and Accessibility.


  The CitedBy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CitedBy''s developer surface includes engineering blog, documentation, pricing, and 19 more developer resources.'
plans:
- name: CitedBy Plans Pricing
  plan_count: 1
  slug: citedby-eu-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: CitedBy API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: citedby-eu-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 40.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 62.6
    developer_ergonomics: 11.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/citedby-eu/citedby-eu-2026-12-08T200107.png
security:
- kind: domain-security
  name: CitedBy Domain Security
  slug: citedby-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CitedBy Vulnerability Disclosure
  slug: citedby-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: citedby-eu
tags:
- Company
- Artificial Intelligence
- SEO
- Website Audit
- Accessibility
website: https://citedby.eu
---
