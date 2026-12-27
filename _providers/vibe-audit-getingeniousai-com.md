---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ingenious AI Agentic Access
  operation_count: 9
  slug: vibe-audit-getingeniousai-com-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://vibe-audit.getingeniousai.com
  baseurl_source: declared
  description: Creates Vibe-Code Audit jobs, lists past audits and retrieves an audit's results by job id, authenticated with an X-API-Key header.
  name: Ingenious AI Audits API
  slug: vibe-audit-getingeniousai-com-audits-api
- baseURL: https://vibe-audit.getingeniousai.com
  baseurl_source: declared
  description: Reports the health and availability of the Vibe-Code Audit platform.
  name: Ingenious AI Health API
  slug: vibe-audit-getingeniousai-com-health-api
- baseURL: https://vibe-audit.getingeniousai.com
  baseurl_source: declared
  description: Reports usage for the calling API key on the Vibe-Code Audit platform.
  name: Ingenious AI Usage API
  slug: vibe-audit-getingeniousai-com-usage-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/capabilities/vibe-audit-getingeniousai-com-capability-edges.yml
  title: Ingenious AI Business Capability Map
  type: CapabilityMap
  url: capabilities/vibe-audit-getingeniousai-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/authentication/vibe-audit-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vibe-audit-getingeniousai-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/agentic-access/vibe-audit-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vibe-audit-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/plans/vibe-audit-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibe-audit-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/rules/vibe-audit-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vibe-audit-getingeniousai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/json-ld/vibe-audit-getingeniousai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vibe-audit-getingeniousai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/vocabulary/vibe-audit-getingeniousai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vibe-audit-getingeniousai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/data-model/vibe-audit-getingeniousai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vibe-audit-getingeniousai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/errors/vibe-audit-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vibe-audit-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/conformance/vibe-audit-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibe-audit-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/llms/vibe-audit-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibe-audit-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/well-known/vibe-audit-getingeniousai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibe-audit-getingeniousai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/well-known/vibe-audit-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibe-audit-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/well-known/vibe-audit-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibe-audit-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/well-known/vibe-audit-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibe-audit-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/hosts/vibe-audit-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibe-audit-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/vendors/vibe-audit-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibe-audit-getingeniousai-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://vibe-audit.getingeniousai.com/help
- group: auth
  title: ''
  type: Security
  url: https://vibe-audit.getingeniousai.com/security
- group: start
  title: ''
  type: Login
  url: https://vibe-audit.getingeniousai.com/login
- group: auth
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/security/vibe-audit-getingeniousai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vibe-audit-getingeniousai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vibe-audit-getingeniousai-com/security/vibe-audit-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibe-audit-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibe-audit.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://vibe-audit.getingeniousai.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://vibe-audit.getingeniousai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://vibe-audit.getingeniousai.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibe-audit.getingeniousai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibe-audit.getingeniousai.com/terms
created: '2026-11-17'
description: Vibe-Code Audit, offered by Ingenious AI, provides an AI‑generated code security scanner that analyses code snippets, project files, or live URLs for secrets, injection flaws, XSS and other vulnerabilities. The service runs a comprehensive 0‑100 scoring engine, delivering actionable remediation prompts that developers can feed back into their AI code generators. Operated from Belize, Ingenious AI builds practical automation tools to help teams ship AI‑generated software safely and securely.
image: https://vibe-audit.getingeniousai.com/static/hub-master.jpg
jsonld:
- class_count: 2
  name: Vibe Audit Getingeniousai Com Context
  property_count: 6
  slug: vibe-audit-getingeniousai-com-context
layout: provider
modified: '2026-12-04'
name: Ingenious AI
nav: Providers
network: true
overview: 'Ingenious AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Audits API, Health API, and Usage API. Tagged areas include Company, Security, Artificial Intelligence, Code Scanning, and Automation.


  The Ingenious AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ingenious AI''s developer surface includes authentication, support, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Ingenious AI Plans Pricing
  plan_count: 3
  slug: vibe-audit-getingeniousai-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Ingenious AI API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: vibe-audit-getingeniousai-com-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.49
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 29.7
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ingenious AI Authentication
  slug: vibe-audit-getingeniousai-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ingenious AI Domain Security
  slug: vibe-audit-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ingenious AI Vulnerability Disclosure
  slug: vibe-audit-getingeniousai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: vibe-audit-getingeniousai-com-create-and-monitor-audit
  slug: vibe-audit-getingeniousai-com-create-and-monitor-audit
  url: https://artifacts.apis.io/vibe-audit-getingeniousai-com/skills/vibe-audit-getingeniousai-com-create-and-monitor-audit.md
slug: vibe-audit-getingeniousai-com
tags:
- Company
- Security
- Artificial Intelligence
- Code Scanning
- Automation
website: https://vibe-audit.getingeniousai.com
---
