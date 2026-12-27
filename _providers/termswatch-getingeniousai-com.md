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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: TermsWatch (Ingenious AI) Agentic Access
  operation_count: 7
  slug: termswatch-getingeniousai-com-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://termswatch.getingeniousai.com
  baseurl_source: declared
  description: Key‑authenticated /v1 API (Team plan). Send your key as the x‑api‑key header. Successful calls count against the team plan's monthly quota (free 100, pro 1000, team 10000); failed calls are free.
  name: TermsWatch API
  slug: termswatch-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/agentic-access/termswatch-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/termswatch-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/plans/termswatch-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/termswatch-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/rules/termswatch-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/termswatch-getingeniousai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/errors/termswatch-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/termswatch-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/conformance/termswatch-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/termswatch-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/llms/termswatch-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/termswatch-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/well-known/termswatch-getingeniousai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/termswatch-getingeniousai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/well-known/termswatch-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/termswatch-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/well-known/termswatch-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/termswatch-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/well-known/termswatch-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/termswatch-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/hosts/termswatch-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/termswatch-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/vendors/termswatch-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/termswatch-getingeniousai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://termswatch.getingeniousai.com/terms
- group: auth
  title: ''
  type: Security
  url: https://termswatch.getingeniousai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://termswatch.getingeniousai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://termswatch.getingeniousai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://termswatch.getingeniousai.com/login
- group: company
  title: ''
  type: Blog
  url: https://termswatch.getingeniousai.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://termswatch.getingeniousai.com/contact
- group: auth
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/authentication/termswatch-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/termswatch-getingeniousai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/security/termswatch-getingeniousai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/termswatch-getingeniousai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/termswatch-getingeniousai-com/security/termswatch-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/termswatch-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://termswatch.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://termswatch.getingeniousai.com/openapi.json
created: '2026-11-17'
description: TermsWatch (Ingenious AI) provides an AI vendor terms‑of‑service monitoring service. It tracks daily changes to AI providers’ terms, privacy policies and other legal documents, notifying users of updates. The platform offers free monitoring for a limited number of vendors and paid plans for unlimited tracking, advanced alerts, and compliance cross‑walks. Operated by Ingenious AI in Belize, it aims to keep AI developers and businesses informed about contractual shifts that could affect data use, liability, and regulatory compliance.
image: https://termswatch.getingeniousai.com/static/hub-master.jpg
layout: provider
modified: '2026-11-17'
name: TermsWatch (Ingenious AI)
nav: Providers
network: true
overview: 'TermsWatch (Ingenious AI) publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: TermsWatch API. Tagged areas include Company, Artificial Intelligence, Monitoring, Terms of Service, and Privacy.


  The TermsWatch (Ingenious AI) catalog on APIs.io includes 1 Spectral governance ruleset.


  TermsWatch (Ingenious AI)''s developer surface includes pricing, engineering blog, authentication, documentation, and 21 more developer resources.'
plans:
- name: TermsWatch (Ingenious AI) Plans Pricing
  plan_count: 3
  slug: termswatch-getingeniousai-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: TermsWatch (Ingenious AI) API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: termswatch-getingeniousai-com-rules
score:
  band: developing
  composite: 44.5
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
    base: 43.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 25.0
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
  name: TermsWatch (Ingenious AI) Authentication
  slug: termswatch-getingeniousai-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TermsWatch (Ingenious AI) Domain Security
  slug: termswatch-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TermsWatch (Ingenious AI) Vulnerability Disclosure
  slug: termswatch-getingeniousai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: termswatch-getingeniousai-com-list-and-add-vendor
  slug: termswatch-getingeniousai-com-list-and-add-vendor
  url: https://artifacts.apis.io/termswatch-getingeniousai-com/skills/termswatch-getingeniousai-com-list-and-add-vendor.md
slug: termswatch-getingeniousai-com
tags:
- Company
- Artificial Intelligence
- Monitoring
- Terms of Service
- Privacy
website: https://termswatch.getingeniousai.com
---
