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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly documented; no machine‑readable contract found.
  name: PageProofer API
  slug: pageproofer-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pageproofer-com/plans/pageproofer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pageproofer-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pageproofer-com/llms/pageproofer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pageproofer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pageproofer-com/well-known/pageproofer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pageproofer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pageproofer-com/hosts/pageproofer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pageproofer-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.pageproofer.com/register
- group: auth
  href: https://artifacts.apis.io/pageproofer-com/security/pageproofer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pageproofer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pageproofer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pageproofer.com/features/
- group: start
  title: ''
  type: GettingStarted
  url: https://pageproofer.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://pageproofer.com/help/
- group: company
  title: ''
  type: Blog
  url: https://pageproofer.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://pageproofer.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pageproofer.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pageproofer.com/privacy-policy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://pageproofer.com/security-policy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.pageproofer.com/mcp
  - status: 200
    url: https://pageproofer.com/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: PageProofer provides a visual feedback and website proofing tool that enables teams to collect, organize, and act on website feedback directly on the site. It offers features such as sticky‑note style comments, screenshot capture, video recordings, AI‑assisted issue resolution, and integrations with development workflows. Users can start a free 15‑day trial, with plans ranging from $39/month for freelancers to $199/month for agencies, supporting unlimited sites and guest feedback without requiring logins.
image: https://pageproofer.com/images/social/social-visaul-feedback-tool.png?v=ed0e3dff
layout: provider
modified: '2026-11-20'
name: PageProofer
nav: Providers
network: true
overview: 'PageProofer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Websites, Feedback, Visual Tool, Software-as-a-Service, and Collaboration.


  PageProofer''s developer surface includes signup flow, documentation, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: PageProofer Plans Pricing
  plan_count: 3
  slug: pageproofer-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 25.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PageProofer Domain Security
  slug: pageproofer-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pageproofer-com
tags:
- Websites
- Feedback
- Visual Tool
- Software-as-a-Service
- Collaboration
website: https://pageproofer.com/
---
