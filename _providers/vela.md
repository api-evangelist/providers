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
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://tryvela.ai/news/
- group: auth
  href: https://artifacts.apis.io/vela/security/vela-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vela-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vela/security/vela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vela-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryvela.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryvela.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryvela.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:contact@tryvela.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TryVela
- group: auth
  href: https://artifacts.apis.io/vela/security/vela-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vela-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.tryvela.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tryvela.ai/
- group: agent
  href: https://artifacts.apis.io/vela/llms/vela-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vela-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vela/terms/vela-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vela-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vela/privacy/vela-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vela-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vela/eligibility/vela-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vela-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vela/ai-preferences/vela-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vela-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vela/data-license/vela-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vela-data-license.yml
created: '2026-07-17'
description: Vela is an AI scheduling assistant from Y Combinator's Winter 2026 batch that handles the ambiguity that breaks scheduling. Added to any email thread or messaging conversation, it negotiates on the user's behalf — reading context, proposing meeting times across timezones, following up with participants, detecting calendar conflicts, rescheduling, and sending invites once scheduling is finalized. It works across Gmail, Outlook, Slack, Teams, WhatsApp, SMS, and phone, and is used by enterprise recruiters coordinating thousands of multi-party interviews a week as well as executives who need white-glove coordination at scale.
image: https://tryvela.ai/favicon.png
layout: provider
modified: '2026-10-06'
name: Vela
nav: Providers
network: true
overview: 'Vela is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scheduling, Artificial Intelligence, AI Agents, and Meetings.


  Vela''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 17.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 19.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vela/vela-2026-09-02T165628.png
security:
- kind: domain-security
  name: Vela Domain Security
  slug: vela-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vela Vulnerability Disclosure
  slug: vela-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Vela Trust Center
  slug: vela-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA, NIST CSF, NIST AI RMF
slug: vela
tags:
- Company
- Scheduling
- Artificial Intelligence
- AI Agents
- Meetings
- Calendar
- Recruiting
- Productivity
website: https://tryvela.ai
---
