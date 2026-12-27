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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.threadai.com
- group: other
  title: ''
  type: Platform
  url: https://www.threadai.com/platform
- group: company
  title: ''
  type: Blog
  url: https://www.threadai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.threadai.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.threadai.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.threadai.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.threadai.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/thread-ai/security/thread-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thread-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.threadai.com/trust-center
- group: auth
  href: https://artifacts.apis.io/thread-ai/security/thread-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thread-ai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/thread-ai/conformance/thread-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thread-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thread-ai/llms/thread-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thread-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/thread-ai/terms/thread-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thread-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thread-ai/privacy/thread-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thread-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thread-ai/eligibility/thread-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thread-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thread-ai/ai-preferences/thread-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thread-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thread-ai/data-license/thread-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thread-ai-data-license.yml
created: '2026-07-17'
description: Thread AI builds AI orchestration infrastructure for the enterprise. Its platform, Lemma, is a composable AI infrastructure and workflow-orchestration layer for building and running production-grade AI agents and workflows in regulated, mission-critical operations. Lemma pairs a drag-and-drop workflow builder with a code-first SDK and REST, gRPC, and GraphQL API access, adding full audit trails, governance, human-in-the-loop approvals, and reliability controls across email, voice, text, transcription, document extraction, and system-update worker functions. Deployment options span VPC, on-premises, and multi-tenant SaaS, and the platform is SOC 2 Type 2, HIPAA, GDPR, CJIS, and CMMC 2.0 Level 1 aligned (CMMC 2.0 Level 2 and FedRAMP underway). Thread AI is backed by Homebrew and Index Ventures.
image: https://threadai.com/Share-Image.png
layout: provider
modified: '2026-07-21'
name: Thread AI
nav: Providers
network: true
overview: 'Thread AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Orchestration, Workflow Automation, and Agents.


  Thread AI''s developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 18.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.63
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thread-ai/thread-ai-2026-09-02T163606.png
security:
- kind: domain-security
  name: Thread AI Domain Security
  slug: thread-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Thread AI Trust Center
  slug: thread-ai-trust-center
  summary_line: SOC 2 Type 2, HIPAA, GDPR, CJIS, CMMC 2.0 Level 1
slug: thread-ai
tags:
- Company
- Artificial Intelligence
- AI Orchestration
- Workflow Automation
- Agents
- Enterprise
- Governance
- MLOps
website: https://www.threadai.com
---
