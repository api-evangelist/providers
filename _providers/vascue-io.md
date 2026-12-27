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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Vascue Agentic Access
  operation_count: 11
  slug: vascue-io-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://www.vascue.io
  baseurl_source: declared
  description: Authored Markdown written for AI assistants and agents.
  name: Vascue Agent Documents API
  slug: vascue-io-agent-documents-api
- baseURL: https://www.vascue.io
  baseurl_source: declared
  description: Sitemap and robots directives for crawlers.
  name: Vascue Crawl API
  slug: vascue-io-crawl-api
- baseURL: https://www.vascue.io
  baseurl_source: declared
  description: Well-known descriptors for search, MCP, and agent skills.
  name: Vascue Discovery API
  slug: vascue-io-discovery-api
- baseURL: https://www.vascue.io
  baseurl_source: declared
  description: Site pages with HTML and Markdown representations.
  name: Vascue Pages API
  slug: vascue-io-pages-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/vascue-io/capabilities/vascue-io-capability-edges.yml
  title: Vascue Business Capability Map
  type: CapabilityMap
  url: capabilities/vascue-io-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.vascue.io/docs/ISO27001_Certificate_Vascue.pdf
- group: agent
  href: https://artifacts.apis.io/vascue-io/agentic-access/vascue-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vascue-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vascue-io/plans/vascue-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vascue-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vascue-io/rules/vascue-io-rules.yml
  title: ''
  type: Spectral
  url: rules/vascue-io-rules.yml
- group: design
  href: https://artifacts.apis.io/vascue-io/json-ld/vascue-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vascue-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/vascue-io/vocabulary/vascue-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vascue-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vascue-io/data-model/vascue-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vascue-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.vascue.io/security
- group: design
  href: https://artifacts.apis.io/vascue-io/errors/vascue-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vascue-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vascue-io/conformance/vascue-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vascue-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vascue-io/llms/vascue-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vascue-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/vascue-io/well-known/vascue-io-vascue-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vascue-io-vascue-security.txt
- group: auth
  href: https://artifacts.apis.io/vascue-io/well-known/vascue-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vascue-io-security.txt
- group: agent
  href: https://artifacts.apis.io/vascue-io/well-known/vascue-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vascue-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vascue-io/hosts/vascue-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vascue-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/vascue-io/vendors/vascue-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vascue-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vascue.io/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.vascue.io/security
- group: start
  title: ''
  type: Login
  url: https://app.vascue.io/en/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.vascue.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/vascue-io/security/vascue-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vascue-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vascue-io/security/vascue-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vascue-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vascue-io/security/vascue-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vascue-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vascue.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vascue.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.vascue.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vascue.io/privacy-policy
created: '2026-11-27'
description: Vascue provides AI-native healthcare operations automation, offering Front Desk, Insights, and Claims solutions on a unified operational spine. The platform enables staff to maintain control while streamlining patient intake, data analysis, and claim processing, aiming to improve efficiency and accuracy in healthcare settings.
json_schemas:
- name: AgentSkillsIndex
  property_count: 2
  slug: vascue-io-agent-skills-index
- name: AiSearchDescriptor
  property_count: 7
  slug: vascue-io-ai-search-descriptor
- name: MarkdownDocument
  property_count: 0
  slug: vascue-io-markdown-document
jsonld:
- class_count: 2
  name: Vascue Io Context
  property_count: 8
  slug: vascue-io-context
layout: provider
modified: '2026-11-27'
name: Vascue
nav: Providers
network: true
overview: 'Vascue publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent Documents API, Crawl API, Discovery API, and 1 more. Tagged areas include Healthcare, Artificial Intelligence, Automation, and Platform.


  The Vascue catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vascue''s developer surface includes documentation, API reference, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Vascue Plans Pricing
  plan_count: 4
  slug: vascue-io-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Vascue API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: vascue-io-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 12.1
      score: 23.7
      weight: 0.15
    base: 44.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.48
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Vascue Domain Security
  slug: vascue-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vascue Vulnerability Disclosure
  slug: vascue-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Vascue Trust Center
  slug: vascue-io-trust-center
  summary_line: ISO 27001
slug: vascue-io
tags:
- Healthcare
- Artificial Intelligence
- Automation
- Platform
website: https://vascue.io/
---
