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
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: eSIM-Global.VIP Agentic Access
  operation_count: 1
  slug: esim-global-vip-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://esim-global.vip/esimshop/wp-json/esimglobal
  baseurl_source: declared
  description: Prepaid travel eSIM data plans catalog via MCP JSON-RPC API
  name: eSIM Catalog
  slug: esim-catalog
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/esim-global-vip/vocabulary/esim-global-vip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esim-global-vip-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/esim-global-vip/data-model/esim-global-vip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esim-global-vip-data-model.yml
- group: agent
  href: https://artifacts.apis.io/esim-global-vip/agentic-access/esim-global-vip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/esim-global-vip-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/esim-global-vip/rules/esim-global-vip-rules.yml
  title: ''
  type: Spectral
  url: rules/esim-global-vip-rules.yml
- group: agent
  href: https://artifacts.apis.io/esim-global-vip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://esim-global.vip/esimshop/en-gb/privacy-policy/
- group: design
  href: https://artifacts.apis.io/esim-global-vip/conformance/esim-global-vip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esim-global-vip-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esim-global-vip/llms/esim-global-vip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esim-global-vip-llms.txt
- group: auth
  href: https://artifacts.apis.io/esim-global-vip/well-known/esim-global-vip-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/esim-global-vip-security.txt
- group: agent
  href: https://artifacts.apis.io/esim-global-vip/well-known/esim-global-vip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esim-global-vip-well-known.yml
- group: other
  href: https://artifacts.apis.io/esim-global-vip/hosts/esim-global-vip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esim-global-vip-hosts.yml
- group: other
  href: https://artifacts.apis.io/esim-global-vip/vendors/esim-global-vip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esim-global-vip-vendors.yml
- group: auth
  href: https://artifacts.apis.io/esim-global-vip/security/esim-global-vip-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/esim-global-vip-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/esim-global-vip/security/esim-global-vip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esim-global-vip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esim-global.vip/
- group: operate
  title: ''
  type: Support
  url: https://esim-global.vip/esimshop/contact/
- group: company
  title: ''
  type: Blog
  url: https://blog.ibipoint.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esim-global.vip/esimshop/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esim-global.vip/esimshop/terms-of-service/
created: '2026-11-07'
description: eSIM-Global.VIP, operated by IbiPoint Ltd, offers prepaid eSIM data plans for travelers covering over 200 destinations worldwide. The service provides instant eSIM activation with premium 4G/5G connectivity, no contracts, and a transparent pricing model. Customers can purchase and manage eSIMs via the website or mobile apps for iOS and Android, with support available through multiple channels. The platform emphasizes global coverage, easy onboarding, and compliance with privacy regulations.
image: https://esim-global.vip/esimshop/og-image.png
json_schemas:
- name: JsonRpcRequest
  property_count: 0
  slug: esim-global-vip-json-rpc-request
layout: provider
modified: '2026-11-07'
name: eSIM-Global.VIP
nav: Providers
network: true
overview: 'eSIM-Global.VIP is listed with 1 API on the [APIs.io](https://apis.io/) network: eSIM Catalog. Tagged areas include Company, eSIM, Travel, Telecommunications, and Prepaid.


  The eSIM-Global.VIP catalog on APIs.io includes 1 Spectral governance ruleset.


  eSIM-Global.VIP''s developer surface includes support, engineering blog, and 17 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: eSIM-Global.VIP API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: esim-global-vip-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 20.4
      score: 23.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.39
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 17.1
    developer_ergonomics: 13.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: eSIM-Global.VIP Domain Security
  slug: esim-global-vip-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: eSIM-Global.VIP Vulnerability Disclosure
  slug: esim-global-vip-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: esim-global-vip
tags:
- Company
- eSIM
- Travel
- Telecommunications
- Prepaid
website: https://esim-global.vip/
---
