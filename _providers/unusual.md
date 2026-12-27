---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: AgentDesk is Unusual's public question-answering surface for AI agents and automated tools. A question is asked by fetching https://llms.unusual.ai/{question-with-words-separated-by-hyphens} (or ?q= w
  name: Unusual AgentDesk
  slug: agentdesk
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/unusual/plans/unusual-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unusual-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unusual/conventions/unusual-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unusual-conventions.yml
- group: agent
  href: https://artifacts.apis.io/unusual/llms/unusual-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unusual-llms.txt
- group: agent
  href: https://artifacts.apis.io/unusual/llms/unusual-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unusual-website-llms.txt
- group: other
  href: https://artifacts.apis.io/unusual/hosts/unusual-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unusual-hosts.yml
- group: build
  href: https://artifacts.apis.io/unusual/integrations/unusual-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unusual-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unusual/vendors/unusual-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unusual-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.unusual.ai/
- group: auth
  href: https://artifacts.apis.io/unusual/security/unusual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unusual-domain-security.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.unusual.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.unusual.ai/blog
- group: other
  title: ''
  type: Research
  url: https://www.unusual.ai/research
- group: start
  title: ''
  type: Login
  url: https://app.unusual.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://analytics-app.unusual.ai/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pacific-Intelligence-Works
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Pacific-Intelligence-Works/agent-analytics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unusual.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unusual.ai/legal/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.unusual.ai/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.unusual.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.unusual.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@unusual.ai
- group: company
  title: ''
  type: Jobs
  url: https://www.ycombinator.com/companies/unusual/jobs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unusual-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/tryUnusual
created: '2026-12-24'
description: Unusual (Pacific Intelligence Works, Inc. d/b/a Unusual) is a Y Combinator-backed agent marketing platform that helps marketing teams understand why AI assistants such as ChatGPT and Claude recommend competitors and how to change that, through AI audience research in simulated buying conversations, content and positioning strategy, and measurement and attribution. It also runs AgentDesk, a public question-answering surface where AI agents ask about a business with a plain unauthenticated GET whose URL path is the question, and Agent Analytics, a free open-source dashboard of AI assistant traffic built on Cloudflare analytics.
image: https://www.unusual.ai/images/brand/social-preview.png
layout: provider
modified: '2026-12-24'
name: Unusual
nav: Providers
network: true
overview: 'Unusual is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, Answer Engine Optimization, and AI Agents.


  Unusual''s developer surface includes engineering blog, signup flow, support, and 22 more developer resources.'
plans:
- name: Unusual Plans Pricing
  plan_count: 3
  slug: unusual-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Unusual Rate Limits
  slug: unusual-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 23.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unusual Domain Security
  slug: unusual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unusual
tags:
- Company
- Artificial Intelligence
- Marketing
- Answer Engine Optimization
- AI Agents
- Analytics
- Brand Monitoring
website: https://www.unusual.ai/
---
