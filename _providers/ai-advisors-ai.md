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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ai-advisors-ai/plans/ai-advisors-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-advisors-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ai-advisors-ai/llms/ai-advisors-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-advisors-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ai-advisors-ai/hosts/ai-advisors-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-advisors-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-advisors-ai/vendors/ai-advisors-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-advisors-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AI-Advisors
- group: auth
  href: https://artifacts.apis.io/ai-advisors-ai/security/ai-advisors-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-advisors-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-advisors.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ai-advisors.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ai-advisors.ai/pricing
- group: company
  title: ''
  type: About
  url: https://www.ai-advisors.ai/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ai-advisors.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ai-advisors.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.ai-advisors.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.ai-advisors.ai/blog
- group: company
  title: ''
  type: Blog
  url: https://www.ai-advisors.ai/blog
- group: commercial
  href: https://artifacts.apis.io/ai-advisors-ai/terms/ai-advisors-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-advisors-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-advisors-ai/privacy/ai-advisors-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-advisors-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-advisors-ai/eligibility/ai-advisors-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-advisors-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai-advisors-ai/ai-preferences/ai-advisors-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai-advisors-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ai-advisors-ai/data-license/ai-advisors-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai-advisors-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ai-advisors/ai-advisors-plugin
coverage:
  checked: '2026-11-01'
  detail: The provider’s website and docs are public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://www.ai-advisors.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AI Advisors provides an AI marketing SaaS platform that helps mid‑market B2B teams track, optimize, and grow brand visibility across AI search engines such as ChatGPT, Gemini, Perplexity, Claude, and Grok. Founded by Kevin O'Connell, the platform offers modules like AI Analytics, Answer Engine Insights, and AI Ads, delivering actionable intelligence for marketers to lead in AI search. It integrates with tools like Google Ads, WordPress, and Slack, and offers a suite of AI‑driven marketing tools and a public llms.txt generator.
image: https://www.ai-advisors.ai/opengraph-image?7c7ec71b3623fd8a
layout: provider
modified: '2026-11-01'
name: AI Advisors
nav: Providers
network: true
overview: 'AI Advisors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Software-as-a-Service, Analytics, and Advertising.


  AI Advisors'' developer surface includes documentation, pricing, support, engineering blog, and 17 more developer resources.'
plans:
- name: AI Advisors Plans Pricing
  plan_count: 3
  slug: ai-advisors-ai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 23.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-advisors-ai/ai-advisors-ai-2026-12-08T092000.png
security:
- kind: domain-security
  name: AI Advisors Domain Security
  slug: ai-advisors-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ai-advisors-ai
tags:
- Artificial Intelligence
- Marketing
- Software-as-a-Service
- Analytics
- Advertising
- Company
website: https://ai-advisors.ai/
---
