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
    agent_skills: documented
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
  score: 13.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at ResponseHub documentation site, providing endpoints for security questionnaire automation.
  name: ResponseHub API
  slug: responsehub-api
- description: 'ResponseHub API as documented publicly: 69 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: ResponseHub API
  slug: responsehub-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/responsehub-ai/plans/responsehub-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/responsehub-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/responsehub-ai/rules/responsehub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/responsehub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/responsehub-ai/vocabulary/responsehub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/responsehub-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/responsehub-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/responsehub-ai/conformance/responsehub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/responsehub-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/responsehub-ai/hosts/responsehub-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/responsehub-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/responsehub-ai/vendors/responsehub-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/responsehub-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://responsehub.ai/legal/security/
- group: docs
  title: ''
  type: Documentation
  url: https://responsehub.ai/hecvat/organization/documentation/
- group: auth
  href: https://artifacts.apis.io/responsehub-ai/security/responsehub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/responsehub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://responsehub.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://responsehub.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://responsehub.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://responsehub.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://responsehub.ai/legal/privacy/
- group: operate
  title: ''
  type: HelpCenter
  url: https://responsehub.ai/help/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite documentation pages.
  evidence:
  - status: 0
    url: https://api.responsehub.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ResponseHub provides security questionnaire automation software, leveraging AI to streamline RFP and security review processes. The platform offers a knowledge base, Chrome extension, and integrations such as Slack, enabling teams to assign, review, and answer questionnaires efficiently. Hosted on DigitalOcean with AWS Bedrock for AI, it ensures data encryption, GDPR compliance, and ISO 27001/SOC 2 certifications. Features include exportable CSV data, role‑based permissions, MFA, and audit logging, targeting MSSPs and enterprises seeking faster security compliance.
image: https://responsehub.ai/_astro/og-home.CLKKFetM_2iIN2f.jpg
layout: provider
modified: '2026-11-23'
name: ResponseHub
nav: Providers
network: true
overview: 'ResponseHub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Automation, Artificial Intelligence, Questionnaire, and Software-as-a-Service.


  The ResponseHub catalog on APIs.io includes 1 Spectral governance ruleset.


  ResponseHub''s developer surface includes documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: ResponseHub Plans Pricing
  plan_count: 3
  slug: responsehub-ai-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: ResponseHub API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: responsehub-ai-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 28.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 22.6
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ResponseHub Domain Security
  slug: responsehub-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: responsehub-ai
tags:
- Security
- Automation
- Artificial Intelligence
- Questionnaire
- Software-as-a-Service
website: https://responsehub.ai/
---
