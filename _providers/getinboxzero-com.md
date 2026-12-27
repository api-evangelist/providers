---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Inbox Zero Agentic Access
  operation_count: 8
  slug: getinboxzero-com-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://www.getinboxzero.com/api/v1
  baseurl_source: declared
  description: The Rules API from Inbox Zero — 2 operation(s) for rules.
  name: Inbox Zero Rules API
  slug: getinboxzero-com-rules-api
- baseURL: https://www.getinboxzero.com/api/v1
  baseurl_source: declared
  description: The Senders API from Inbox Zero — 1 operation(s) for senders.
  name: Inbox Zero Senders API
  slug: getinboxzero-com-senders-api
- baseURL: https://www.getinboxzero.com/api/v1
  baseurl_source: declared
  description: The Stats API from Inbox Zero — 2 operation(s) for stats.
  name: Inbox Zero Stats API
  slug: getinboxzero-com-stats-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/getinboxzero-com/agentic-access/getinboxzero-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getinboxzero-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getinboxzero-com/plans/getinboxzero-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getinboxzero-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getinboxzero-com/rules/getinboxzero-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getinboxzero-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getinboxzero-com/json-ld/getinboxzero-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getinboxzero-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getinboxzero-com/vocabulary/getinboxzero-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getinboxzero-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getinboxzero-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getinboxzero-com/data-model/getinboxzero-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getinboxzero-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/getinboxzero-com/cli/getinboxzero-com-cli.yml
  title: ''
  type: CLI
  url: cli/getinboxzero-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.getinboxzero.com/
- group: auth
  href: https://artifacts.apis.io/getinboxzero-com/authentication/getinboxzero-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getinboxzero-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getinboxzero-com/errors/getinboxzero-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getinboxzero-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getinboxzero-com/conformance/getinboxzero-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getinboxzero-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getinboxzero-com/llms/getinboxzero-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getinboxzero-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getinboxzero-com/a2a/getinboxzero-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getinboxzero-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getinboxzero-com/well-known/getinboxzero-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getinboxzero-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getinboxzero-com/hosts/getinboxzero-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getinboxzero-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getinboxzero-com/vendors/getinboxzero-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getinboxzero-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getinboxzero.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.getinboxzero.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getinboxzero.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getinboxzero.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.getinboxzero.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trust-center
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.getinboxzero.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.getinboxzero.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getinboxzero.com/essentials/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getinboxzero.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getinboxzero.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/getinboxzero-com/security/getinboxzero-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getinboxzero-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getinboxzero-com/security/getinboxzero-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getinboxzero-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getinboxzero.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getinboxzero.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getinboxzero.com/.well-known/skills/index.json
created: '2026-11-09'
description: 'getinboxzero-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.getinboxzero.com/opengraph-image.jpg?opengraph-image.2_3tl_gj8wvk_.jpg
jsonld:
- class_count: 1
  name: Getinboxzero Com Context
  property_count: 1
  slug: getinboxzero-com-context
layout: provider
modified: '2026-11-09'
name: Inbox Zero
nav: Providers
network: true
overview: 'Inbox Zero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Rules API, Senders API, and Stats API. Tagged areas include Email Management, AI Assistant, Email Automation, and Open Source.


  The Inbox Zero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inbox Zero''s developer surface includes CLI, authentication, support, pricing, changelog, engineering blog, getting-started guide, and 26 more developer resources.'
plans:
- name: Inbox Zero Plans Pricing
  plan_count: 3
  slug: getinboxzero-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Inbox Zero API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: getinboxzero-com-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 17.9
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.19
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 57.6
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getinboxzero-com/getinboxzero-com-2026-12-08T212103.png
security:
- kind: authentication
  name: Inbox Zero Authentication
  slug: getinboxzero-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Inbox Zero Domain Security
  slug: getinboxzero-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Inbox Zero Trust Center
  slug: getinboxzero-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 1
skills:
- name: rules-management
  slug: getinboxzero-com-rules-management
  url: https://artifacts.apis.io/getinboxzero-com/skills/getinboxzero-com-rules-management.md
slug: getinboxzero-com
tags:
- Email Management
- AI Assistant
- Email Automation
- Open Source
website: https://getinboxzero.com/
---
