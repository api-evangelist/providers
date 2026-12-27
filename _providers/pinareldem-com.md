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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Pınar Eldem Hukuk & Danışmanlık Agentic Access
  operation_count: 4
  slug: pinareldem-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://pinareldem.com
  baseurl_source: declared
  description: The Buro API from Pınar Eldem Hukuk & Danışmanlık — 1 operation(s) for buro.
  name: Pınar Eldem Hukuk & Danışmanlık Buro API
  slug: pinareldem-com-buro-api
- baseURL: https://pinareldem.com
  baseurl_source: declared
  description: The Kontrol Listesi API from Pınar Eldem Hukuk & Danışmanlık — 1 operation(s) for kontrol listesi.
  name: Pınar Eldem Hukuk & Danışmanlık Kontrol Listesi API
  slug: pinareldem-com-kontrol-listesi-api
- baseURL: https://pinareldem.com
  baseurl_source: declared
  description: The On Degerlendirme API from Pınar Eldem Hukuk & Danışmanlık — 1 operation(s) for on degerlendirme.
  name: Pınar Eldem Hukuk & Danışmanlık On Degerlendirme API
  slug: pinareldem-com-on-degerlendirme-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/pinareldem-com/agentic-access/pinareldem-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinareldem-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pinareldem-com/rules/pinareldem-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pinareldem-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pinareldem-com/errors/pinareldem-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinareldem-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pinareldem-com/conformance/pinareldem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinareldem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinareldem-com/llms/pinareldem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinareldem-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pinareldem-com/hosts/pinareldem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinareldem-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinareldem-com/vendors/pinareldem-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinareldem-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinareldem.com/en/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinareldem.com/en/privacy-notice
- group: docs
  title: ''
  type: APIReference
  url: https://pinareldem.com/en/ai-projects/guides
- group: auth
  href: https://artifacts.apis.io/pinareldem-com/security/pinareldem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinareldem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinareldem.com/
created: '2026-11-21'
description: Pınar Eldem Hukuk & Danışmanlık, İstanbul Maltepe’de hizmet veren bir hukuk bürosudur. Boşanma, aile hukuku, icra ve iflas, konkordato, ağır ceza ve sözleşme hukuku gibi alanlarda uzmanlaşmıştır. Ayrıca yapay zekâ destekli web ve mobil projeler için KVKV uyumu ve hukuki metin denetimi hizmeti sunar. Müşterilerine kişisel veri koruma, aydınlatma metni, çerez politikası ve mesafeli satış sözünleri gibi konularda danışmanlık sağlar.
image: https://pinareldem.com/og.jpg
layout: provider
modified: '2026-11-21'
name: Pınar Eldem Hukuk & Danışmanlık
nav: Providers
network: true
overview: 'Pınar Eldem Hukuk & Danışmanlık publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Buro API, Kontrol Listesi API, and On Degerlendirme API. Tagged areas include Law, Legal Services, Istanbul, Family Law, and AI Compliance.


  The Pınar Eldem Hukuk & Danışmanlık catalog on APIs.io includes 1 Spectral governance ruleset.


  Pınar Eldem Hukuk & Danışmanlık''s developer surface includes API reference and 11 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Pınar Eldem Hukuk & Danışmanlık API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: pinareldem-com-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 44.9
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Pınar Eldem Hukuk & Danışmanlık Domain Security
  slug: pinareldem-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pinareldem-com
tags:
- Law
- Legal Services
- Istanbul
- Family Law
- AI Compliance
website: https://pinareldem.com/
---
