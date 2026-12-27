---
access_model:
  confidence: medium
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://symbl.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://symbl.ai/developers/
- group: company
  title: ''
  type: Blog
  url: https://symbl.ai/developers/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/symblai
- group: commercial
  title: ''
  type: Pricing
  url: https://symbl.ai/company/pricing/
- group: operate
  title: ''
  type: Support
  url: https://symbl.ai/service-and-support/support/support-plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://symbl.ai/termsofservice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://symbl.ai/privacy-policy/
- group: build
  href: https://artifacts.apis.io/symblai/packages/symblai-packages.yml
  title: ''
  type: Packages
  url: packages/symblai-packages.yml
- group: build
  href: https://artifacts.apis.io/symblai/packages/symblai-packages.yml
  title: ''
  type: SDKs
  url: packages/symblai-packages.yml
- group: design
  href: https://artifacts.apis.io/symblai/components/symblai-components.yml
  title: ''
  type: Components
  url: components/symblai-components.yml
- group: auth
  href: https://artifacts.apis.io/symblai/security/symblai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/symblai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/symblai/llms/symblai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/symblai-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/symblai/symbl-docs
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/symbldotai/workspace/symbl-ai/overview
- group: design
  href: https://artifacts.apis.io/symblai/lifecycle/symblai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/symblai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/symblai/changelog/symblai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/symblai-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/symblai/plans/symblai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/symblai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/symblai/rate-limits/symblai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/symblai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/symblai/conformance/symblai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/symblai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/symblai/conformance/symblai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/symblai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/symblai/security/symblai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/symblai-trust-center.yml
coverage:
  checked: '2026-08-14'
  detail: Symbl.ai's developer program no longer exists — api.symbl.ai, docs.symbl.ai, platform.symbl.ai, nebula.symbl.ai and integrations.symbl.ai were all removed from DNS after the Invoca acquisition, so there is no endpoint to call and the Sign-up button on the still-live pricing page points at a host that does not resolve.
  evidence:
  - status: 0
    url: https://api.symbl.ai/
  - status: 0
    url: https://docs.symbl.ai/
  - status: 0
    url: https://platform.symbl.ai/#/signup
  - status: 404
    url: https://symbl.ai/openapi.json
  - status: 200
    url: https://symbl.ai/company/pricing/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Symbl.ai is a conversation-intelligence platform for understanding and generating insights from human conversations across voice, video, and text. Its developer platform exposed Async, Streaming, and Telephony APIs plus the Nebula LLM for real-time speech-to-text and conversational insights — action items, topics, questions, follow-ups, sentiment, and custom trackers — with first-party SDKs for JavaScript, Web (browser), Python, and Go. Symbl.ai was acquired by Invoca (announced 2025-05-28) and the standalone developer platform is decommissioned: api.symbl.ai, docs.symbl.ai, platform.symbl.ai, nebula.symbl.ai and integrations.symbl.ai all fail to resolve in DNS as of 2026-08-14, so no endpoint is callable and no account can be created. What survives is real and public — the open-sourced documentation repository (github.com/symblai/symbl-docs), first-party Postman workspaces, the client SDKs on npm, PyPI and pkg.go.dev (newest release 2024-11-18), and the live marketing, blog,
  pricing and SOC 2 / HIPAA / PCI / GDPR compliance pages.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/symblai.png
layout: provider
modified: '2026-08-14'
name: Symbl.ai
nav: Providers
network: true
overview: 'Symbl.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversation Intelligence, Speech-to-Text, Voice AI, and Artificial Intelligence.


  Symbl.ai''s developer surface includes engineering blog, pricing, support, documentation, changelog, and 17 more developer resources.'
plans:
- name: Symbl.ai Plans Pricing
  plan_count: 3
  slug: symblai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 8
  name: Symbl.ai Rate Limits
  slug: symblai-rate-limits
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 17.9
      score: 13.1
      weight: 0.15
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 51.0
    catalog_earned_first_party: 24.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 47.6
  previous_composite: 31.2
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/symblai/symblai-2026-09-02T161443.png
security:
- kind: domain-security
  name: Symbl.ai Domain Security
  slug: symblai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Symbl.ai Trust Center
  slug: symblai-trust-center
  summary_line: SOC 2 Type II, HIPAA, PCI DSS, GDPR, CSA CAIQ
slug: symblai
tags:
- Company
- Conversation Intelligence
- Speech-to-Text
- Voice AI
- Artificial Intelligence
- Machine Learning
- Real-Time
- SDK
website: https://symbl.ai/
---
