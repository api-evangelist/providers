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
api_count: 1
apis:
- description: VoiceCare AI provides a developer API documented on the pricing page.
  name: VoiceCare AI API
  slug: voicecare-ai-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://voicecare.ai/security
- group: agent
  href: https://artifacts.apis.io/voicecare-ai/llms/voicecare-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicecare-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/voicecare-ai/hosts/voicecare-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voicecare-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/voicecare-ai/vendors/voicecare-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voicecare-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voicecare.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://voicecare.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voicecare.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://voicecare.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://voicecare.ai/press
- group: company
  title: ''
  type: Blog
  url: https://voicecare.ai/blog
- group: auth
  href: https://artifacts.apis.io/voicecare-ai/security/voicecare-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voicecare-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/voicecare-ai/security/voicecare-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicecare-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicecare.ai
coverage:
  checked: '2026-12-25'
  detail: Pricing page provides API info but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://voicecare.ai/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: VoiceCare AI provides agentic AI solutions that automate the entire healthcare revenue cycle, from patient intake through claim submission, integrating natively with major EHR systems and payer portals. The platform leverages voice interfaces and legacy system connectors to streamline billing, reduce errors, and accelerate reimbursements, positioning itself as a cutting‑edge tool for hospitals and health providers seeking AI‑driven efficiency.
image: https://voicecare.ai/og-default.png
layout: provider
modified: '2026-12-24'
name: VoiceCare AI
nav: Providers
network: true
overview: 'VoiceCare AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue Cycle Management, Healthcare AI, AI Agents, Dental, and Medical Practices.


  VoiceCare AI''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VoiceCare AI Domain Security
  slug: voicecare-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: VoiceCare AI Trust Center
  slug: voicecare-ai-trust-center
  summary_line: SOC 2, HIPAA
slug: voicecare-ai
tags:
- Revenue Cycle Management
- Healthcare AI
- AI Agents
- Dental
- Medical Practices
- Payer Integration
website: https://voicecare.ai
---
