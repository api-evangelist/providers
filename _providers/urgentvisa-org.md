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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UrgentVisa Agentic Access
  operation_count: 10
  slug: urgentvisa-org-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Visa requirements for any passport and any destination.
  name: Urgent VISA API
  slug: urgent-visa-api
- baseURL: https://urgentvisa.org
  baseurl_source: declared
  description: The Destinations API from UrgentVisa — 1 operation(s) for destinations.
  name: UrgentVisa Destinations API
  slug: urgentvisa-org-destinations-api
- baseURL: https://urgentvisa.org
  baseurl_source: declared
  description: The Extension API from UrgentVisa — 1 operation(s) for extension.
  name: UrgentVisa Extension API
  slug: urgentvisa-org-extension-api
- baseURL: https://urgentvisa.org
  baseurl_source: declared
  description: The Nationalities API from UrgentVisa — 1 operation(s) for nationalities.
  name: UrgentVisa Nationalities API
  slug: urgentvisa-org-nationalities-api
- baseURL: https://urgentvisa.org
  baseurl_source: declared
  description: The Passport API from UrgentVisa — 1 operation(s) for passport.
  name: UrgentVisa Passport API
  slug: urgentvisa-org-passport-api
- baseURL: https://urgentvisa.org
  baseurl_source: declared
  description: The Visa API from UrgentVisa — 1 operation(s) for visa.
  name: UrgentVisa Visa API
  slug: urgentvisa-org-visa-api
artifact_total: 13
common:
- group: auth
  title: ''
  type: Security
  url: https://urgentvisa.org/en/legal
- group: agent
  href: https://artifacts.apis.io/urgentvisa-org/agentic-access/urgentvisa-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/urgentvisa-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/urgentvisa-org/rules/urgentvisa-org-rules.yml
  title: ''
  type: Spectral
  url: rules/urgentvisa-org-rules.yml
- group: design
  href: https://artifacts.apis.io/urgentvisa-org/json-ld/urgentvisa-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/urgentvisa-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/urgentvisa-org/vocabulary/urgentvisa-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/urgentvisa-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/urgentvisa-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/urgentvisa-org/data-model/urgentvisa-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/urgentvisa-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/urgentvisa-org/conformance/urgentvisa-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urgentvisa-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/urgentvisa-org/llms/urgentvisa-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urgentvisa-org-llms.txt
- group: other
  href: https://artifacts.apis.io/urgentvisa-org/a2a/urgentvisa-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/urgentvisa-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/urgentvisa-org/mcp/urgentvisa-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/urgentvisa-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/urgentvisa-org/mcp/urgentvisa-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/urgentvisa-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/urgentvisa-org/well-known/urgentvisa-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/urgentvisa-org-security.txt
- group: agent
  href: https://artifacts.apis.io/urgentvisa-org/well-known/urgentvisa-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urgentvisa-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/urgentvisa-org/hosts/urgentvisa-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/urgentvisa-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/urgentvisa-org/vendors/urgentvisa-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/urgentvisa-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urgentvisa.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urgentvisa.org/privacy/
- group: auth
  href: https://artifacts.apis.io/urgentvisa-org/security/urgentvisa-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/urgentvisa-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/urgentvisa-org/security/urgentvisa-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urgentvisa-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urgentvisa.org/
created: '2026-11-27'
description: UrgentVisa provides a fast, user‑friendly platform that aggregates emergency visa requirements worldwide. Travelers can select their passport and destination to instantly see entry rules, required documents, processing times, and optional services such as insurance, eSIM, money transfers, and flight deals, all in one place. The service aims to simplify urgent travel planning and help users obtain visas quickly and legally.
image: https://urgentvisa.org/assets/og-image.png
jsonld:
- class_count: 1
  name: Urgentvisa Org Context
  property_count: 12
  slug: urgentvisa-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at urgentvisa.org.
  name: UrgentVisa MCP Server
  slug: urgentvisa-org-mcp-yml
modified: '2026-11-27'
name: UrgentVisa
nav: Providers
network: true
overview: 'UrgentVisa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Destinations API, Extension API, Nationalities API, and 3 more. Tagged areas include Company, Travel, Visa, Emergency, and Platform.


  The UrgentVisa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: UrgentVisa API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: urgentvisa-org-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 32.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 52.6
    developer_ergonomics: 6.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: UrgentVisa Domain Security
  slug: urgentvisa-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UrgentVisa Vulnerability Disclosure
  slug: urgentvisa-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: visa-lookup
  slug: urgentvisa-org-visa_lookup
  url: https://artifacts.apis.io/urgentvisa-org/skills/urgentvisa-org-visa_lookup.md
slug: urgentvisa-org
tags:
- Company
- Travel
- Visa
- Emergency
- Platform
website: https://urgentvisa.org/
---
