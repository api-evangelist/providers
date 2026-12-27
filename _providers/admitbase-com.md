---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public MCP endpoint providing tools to search schools, get stats, and calculate match scores without authentication.
  name: AdmitBase MCP API
  slug: admitbase-mcp-api
- description: 'AdmitBase API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-31); not the provider''s own document.'
  name: AdmitBase API
  slug: admitbase-com-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/admitbase-com/rules/admitbase-com-rules.yml
  title: ''
  type: Spectral
  url: rules/admitbase-com-rules.yml
- group: design
  href: https://artifacts.apis.io/admitbase-com/vocabulary/admitbase-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/admitbase-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/admitbase-com/conformance/admitbase-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/admitbase-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/admitbase-com/llms/admitbase-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/admitbase-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/admitbase-com/mcp/admitbase-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/admitbase-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/admitbase-com/well-known/admitbase-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/admitbase-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/admitbase-com/hosts/admitbase-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/admitbase-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/admitbase-com/vendors/admitbase-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/admitbase-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/admitbase-com/security/admitbase-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/admitbase-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://admitbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://admitbase.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://admitbase.com/.well-known/mcp.json
- group: operate
  title: ''
  type: Support
  url: https://admitbase.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://admitbase.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://admitbase.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://admitbase.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://admitbase.com/privacy
- group: commercial
  href: https://artifacts.apis.io/admitbase-com/terms/admitbase-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/admitbase-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/admitbase-com/privacy/admitbase-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/admitbase-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/admitbase-com/eligibility/admitbase-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/admitbase-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/admitbase-com/ai-preferences/admitbase-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/admitbase-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://admitbase.com/.well-known/agent-skills/index.json
created: '2026-10-31'
description: AdmitBase is a professional-school admissions data platform. It compares an applicant's GPA and standardised test score against the admitted‑student figures each school itself published, and returns a 0‑100 match score classified as Safety, Target, Reach or Far Reach. See your real chances at every law, medical, and dental school — your GPA and test score against admitted‑student data from official disclosures.
image: https://admitbase.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at admitbase.com.
  name: AdmitBase MCP Server
  slug: admitbase-com-mcp-yml
modified: '2026-10-31'
name: AdmitBase
nav: Providers
network: true
overview: 'AdmitBase is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Admissions, Law, Medical, Dental, and Education.


  The AdmitBase catalog on APIs.io includes 1 Spectral governance ruleset.


  AdmitBase''s developer surface includes documentation, API reference, support, pricing, signup flow, and 17 more developer resources.'
plans:
- name: AdmitBase Plans Pricing
  plan_count: 0
  slug: admitbase-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: AdmitBase Rate Limits
  slug: admitbase-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: AdmitBase API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: admitbase-com-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 18.4
      score: 15.4
      weight: 0.15
    base: 28.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.76
  coverage:
    artifact_dirs: 29
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.2
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/admitbase-com/admitbase-com-2026-12-08T091155.png
security:
- kind: authentication
  name: AdmitBase Authentication
  slug: admitbase-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AdmitBase Domain Security
  slug: admitbase-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: admitbase-com
tags:
- Admissions
- Law
- Medical
- Dental
- Education
website: https://admitbase.com/
---
