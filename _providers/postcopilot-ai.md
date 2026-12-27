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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/postcopilot-ai/security/postcopilot-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/postcopilot-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/postcopilot-ai/llms/postcopilot-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postcopilot-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/postcopilot-ai/well-known/postcopilot-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postcopilot-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/postcopilot-ai/well-known/postcopilot-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postcopilot-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/postcopilot-ai/hosts/postcopilot-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postcopilot-ai-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://postcopilot.ai/blog/
- group: auth
  href: https://artifacts.apis.io/postcopilot-ai/security/postcopilot-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postcopilot-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postcopilot-ai/security/postcopilot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postcopilot-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postcopilot.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postcopilot.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postcopilot.ai/terms
created: '2026-11-21'
description: PostCopilot provides free web tools and Chrome extensions for extracting data from Threads and X/Twitter, including follower/export lists, post downloads, video downloads, and AI‑generated content. The services run entirely on the site or in the browser without requiring user accounts, storing export results only temporarily, and they do not sell or retain user data beyond the session.
image: https://postcopilot.ai/og-cover.png
layout: provider
modified: '2026-11-21'
name: PostCopilot
nav: Providers
network: true
overview: 'PostCopilot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Extraction, Social Media, Chrome Extension, and Artificial Intelligence.


  PostCopilot''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 10.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PostCopilot Domain Security
  slug: postcopilot-ai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: PostCopilot Vulnerability Disclosure
  slug: postcopilot-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: postcopilot-ai
tags:
- Data Extraction
- Social Media
- Chrome Extension
- Artificial Intelligence
website: https://postcopilot.ai/
---
