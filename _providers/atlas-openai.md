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
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/atlas-openai/security/atlas-openai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atlas-openai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/atlas-openai/security/atlas-openai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atlas-openai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atlas-openai/security/atlas-openai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-openai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openai.com/index/chatgpt-atlas/
- group: other
  title: ''
  type: Product
  url: https://openai.com/atlas/
- group: other
  title: ''
  type: Download
  url: https://chatgpt.com/atlas
- group: other
  title: ''
  type: ParentCompany
  url: https://openai.com/
- group: company
  title: ''
  type: Blog
  url: https://openai.com/blog
- group: company
  title: ''
  type: News
  url: https://openai.com/news
- group: operate
  title: ''
  type: Support
  url: https://help.openai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openai.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openai.com/policies/terms-of-use
- group: commercial
  title: ''
  type: Pricing
  url: https://openai.com/chatgpt/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openai.com/
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/OpenAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openai
- group: other
  title: ''
  type: Notes
  url: ''
- group: commercial
  href: https://artifacts.apis.io/atlas-openai/terms/atlas-openai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlas-openai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlas-openai/privacy/atlas-openai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlas-openai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlas-openai/eligibility/atlas-openai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlas-openai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlas-openai/ai-preferences/atlas-openai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlas-openai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atlas-openai/data-license/atlas-openai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlas-openai-data-license.yml
created: '2026-05-23'
description: ChatGPT Atlas is OpenAI's Chromium-based AI browser, launched October 21, 2025 for macOS, with Windows, iOS, and Android announced as coming soon. It embeds ChatGPT as a sidebar assistant for page summarization, comparison, and cursor-chat text rewriting, plus an Agent Mode (paid Plus/Pro) that can browse and act on the user's behalf to book hotels, create documents, and run multi-step tasks. Consumer browser product with no publicly documented REST API surface.
features:
- Chromium-based AI browser developed by OpenAI
- Released October 21, 2025 (macOS first; Windows, iOS, Android coming)
- ChatGPT sidebar assistant for page summary, comparison, and analysis
- Cursor chat for inline text rewriting on any page
- Browser memory for contextual recall across sessions
- Agent Mode (Plus/Pro paid tiers) for autonomous task execution
- Tab organization with vertical tabs (added Nov 2025)
- Freemium model tied to existing ChatGPT subscriptions
image: https://openai.com/images/atlas-og.png
layout: provider
modified: '2026-05-23'
name: ChatGPT Atlas
nav: Providers
network: true
overview: 'ChatGPT Atlas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Browser, Consumer, Agents, and Chromium.


  ChatGPT Atlas'' developer surface includes engineering blog, product news, support, pricing, and 18 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 20.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 33.3
  previous_composite: 21.7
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
screenshot: https://apis.io/screenshots/atlas-openai/atlas-openai-2026-06-20T172533.png
security:
- kind: domain-security
  name: ChatGPT Atlas Domain Security
  slug: atlas-openai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChatGPT Atlas Vulnerability Disclosure
  slug: atlas-openai-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: ChatGPT Atlas Trust Center
  slug: atlas-openai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, FedRAMP, GDPR, CSA STAR
slug: atlas-openai
tags:
- Artificial Intelligence
- Browser
- Consumer
- Agents
- Chromium
- ChatGPT
- OpenAI
website: https://openai.com/index/chatgpt-atlas/
---
