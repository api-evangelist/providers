---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/owner-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/owner-com/security/owner-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/owner-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/owner-com/llms/owner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/owner-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/owner-com/well-known/owner-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/owner-com-security.txt
- group: auth
  href: https://artifacts.apis.io/owner-com/well-known/owner-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/owner-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/owner-com/well-known/owner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/owner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/owner-com/hosts/owner-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/owner-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/owner-com/integrations/owner-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/owner-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/owner-com/vendors/owner-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/owner-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.owner.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.owner.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.owner.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.owner.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://help.owner.com/en/collections/14143469-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/owner
- group: auth
  href: https://artifacts.apis.io/owner-com/security/owner-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/owner-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://www.owner.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.owner.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/owner-com/security/owner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.owner.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/owner-com
- group: docs
  title: ''
  type: Documentation
  url: https://help.owner.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.owner.com/pricing
- group: commercial
  href: https://artifacts.apis.io/owner-com/plans/owner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/owner-com-plans-pricing.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.owner.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-04'
description: Owner.com is an all-in-one, done-for-you digital platform for independent restaurants - an AI-built website with SEO, commission-free online and direct ordering, a branded mobile app, email/SMS and push marketing, automated campaigns, a loyalty and rewards program, plus delivery and catering management and reporting - sold as a per-location monthly subscription. Owner.com is a closed SaaS product operated as a managed service for small and independent restaurant operators. It does NOT publish a public or partner developer API, SDK, or developer portal, and exposes no documented, self-serve, programmatic endpoints. It advertises "POS integrations" (Toast, Clover, Square) and payment integrations (Stripe, Apple Pay, Google Pay), but these are configured by Owner.com's own team as part of onboarding rather than offered as documented API surfaces to third-party developers. As of this writing there is no programmatic API to model - this entry is documented honestly as a no-public-API
  provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/owner-com.png
layout: provider
modified: '2026-10-06'
name: Owner.com
nav: Providers
network: true
overview: 'Owner.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Online Ordering, Restaurant Marketing, Loyalty, and Website Builder.


  Owner.com''s developer surface includes support, getting-started guide, engineering blog, documentation, pricing, and 19 more developer resources.'
plans:
- name: Owner.com Plans Pricing
  plan_count: 3
  slug: owner-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 20.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.79
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.7
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 9.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/owner-com/owner-com-2026-08-07T191208.png
security:
- kind: domain-security
  name: Owner.com Domain Security
  slug: owner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Owner.com Vulnerability Disclosure
  slug: owner-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: owner-com
tags:
- Restaurant
- Online Ordering
- Restaurant Marketing
- Loyalty
- Website Builder
- Food and Beverage
- Small Business
- Software-as-a-Service
website: https://www.owner.com
---
