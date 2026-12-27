---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/lemonlime/plans/lemonlime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lemonlime-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://lemonlime.ai
- group: company
  title: ''
  type: About
  url: https://lemonlime.ai/about
- group: other
  title: ''
  type: KnowledgeBase
  url: https://lemonlime.ai/knowledge
- group: operate
  title: ''
  type: Support
  url: https://lemonlime.ai/support
- group: company
  title: ''
  type: Blog
  url: https://lemonlime.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lemonlime.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://lemonlime.ai/signup
- group: start
  title: ''
  type: Login
  url: https://lemonlime.ai/login
- group: operate
  title: ''
  type: ContactSales
  url: https://lemonlime.ai/contact-sales
- group: company
  title: ''
  type: Careers
  url: https://lemonlime.ai/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lemonlime.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lemonlime.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lemonlime-ai
- group: auth
  title: ''
  type: Security
  url: https://lemonlime.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://lemonlime.ai/security
- group: auth
  href: https://artifacts.apis.io/lemonlime/security/lemonlime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lemonlime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lemonlime/security/lemonlime-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lemonlime-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lemonlime/security/lemonlime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemonlime-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lemonlime/well-known/lemonlime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lemonlime-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lemonlime/llms/lemonlime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lemonlime-llms.txt
- group: design
  href: https://artifacts.apis.io/lemonlime/conformance/lemonlime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lemonlime-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/lemonlime/terms/lemonlime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lemonlime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lemonlime/privacy/lemonlime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lemonlime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lemonlime/compliance/lemonlime-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lemonlime-compliance.yml
- group: other
  href: https://artifacts.apis.io/lemonlime/eligibility/lemonlime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lemonlime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lemonlime/ai-preferences/lemonlime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lemonlime-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lemonlime/data-license/lemonlime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lemonlime-data-license.yml
created: '2026-07-17'
description: LemonLime is a San Francisco company (Y Combinator, Summer 2026) building what it calls the AI knowledge layer for business — infrastructure that structures a company's documents, processes, customer history, and institutional knowledge into a foundation frontier models (GPT, Claude, Gemini) can retrieve and reason against. The platform connects to existing business systems (CRMs, document stores, ticketing, communication, and finance tools) over the Model Context Protocol (MCP), builds a structured representation of how the business operates, then deploys role- and workflow-specific AI agents on top of it, routing routine work to small fast models and reserving frontier reasoning models for tasks that need them. It is deliberately model-agnostic so the foundation survives frontier model generations. LemonLime does not train on customer business data on any plan, offers optional zero-data-retention, and markets compliance-aligned deployments for regulated industries. It sells
  a packaged SaaS product to non-technical teams and publishes no public developer API, SDKs, or API documentation as of this profile.
image: https://lemonlime.ai/lemonlime-logo.png
layout: provider
modified: '2026-07-19'
name: LemonLime
nav: Providers
network: true
overview: 'LemonLime is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge Management, AI Agents, and Workflow Automation.


  LemonLime''s developer surface includes support, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: LemonLime Plans Pricing
  plan_count: 2
  slug: lemonlime-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 28.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.24
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 30.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lemonlime/lemonlime-2026-07-25T224844.png
security:
- kind: domain-security
  name: LemonLime Domain Security
  slug: lemonlime-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LemonLime Vulnerability Disclosure
  slug: lemonlime-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: LemonLime Trust Center
  slug: lemonlime-trust-center
  summary_line: SOC 2, GDPR, HIPAA, PCI DSS
slug: lemonlime
tags:
- Company
- Artificial Intelligence
- Knowledge Management
- AI Agents
- Workflow Automation
- MCP
- Enterprise Software
- Software-as-a-Service
- Y Combinator
website: https://lemonlime.ai
---
