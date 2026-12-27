---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/marqvision/security/marqvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marqvision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marqvision.com/
- group: company
  title: ''
  type: Blog
  url: https://www.marqvision.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://brand.marqvision.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marqvision
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marqvision.com/marqcommerce-tc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marqvision.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.marqvision.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/marqvision/trust/epgpmrjuuy9q9tkqn5m8um
- group: auth
  title: ''
  type: Compliance
  url: https://www.marqvision.com/blog/marqvision-soc-2-type-ii
- group: design
  href: https://artifacts.apis.io/marqvision/lifecycle/marqvision-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marqvision-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/marqvision/conformance/marqvision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marqvision-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marqvision/well-known/marqvision-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/marqvision-well-known.yml
- group: build
  href: https://artifacts.apis.io/marqvision/packages/marqvision-packages.yml
  title: ''
  type: Packages
  url: packages/marqvision-packages.yml
- group: commercial
  href: https://artifacts.apis.io/marqvision/plans/marqvision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marqvision-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marqvision/rate-limits/marqvision-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marqvision-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/marqvision/llms/marqvision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marqvision-llms.txt
- group: commercial
  href: https://artifacts.apis.io/marqvision/terms/marqvision-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marqvision-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marqvision/privacy/marqvision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marqvision-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marqvision/compliance/marqvision-compliance.yml
  title: ''
  type: Attestations
  url: compliance/marqvision-compliance.yml
- group: other
  href: https://artifacts.apis.io/marqvision/eligibility/marqvision-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marqvision-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/marqvision/data-license/marqvision-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marqvision-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: 'MarqVision runs a real API — its own status page monitors a component named "MarqAI API" and its blog calls the Marq AI Slack app "the first product built on our Action-Enabled API" — but ships zero public developer surface: docs.marqvision.com and developer.marqvision.com do not resolve, api.marqvision.com 404s on every probed path, and access is routed through a customer success manager or the demo waitlist.'
  evidence:
  - status: 200
    url: https://status.marqvision.com/api/v2/components.json
  - status: 404
    url: https://api.marqvision.com/openapi.json
  - status: 404
    url: https://www.marqvision.com/llms.txt
  - status: 200
    url: https://brand.marqvision.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-25'
description: MarqVision is a brand-integrity and intellectual-property protection platform (Y Combinator S21) that uses AI-powered image recognition and semantic analysis to detect and remove counterfeits, unauthorized sellers, brand impersonation and pirated content across more than 1,500 online marketplaces, e-commerce sites, social platforms and app stores. The product line spans MarqCommerce (marketplace enforcement), MarqContents (content and piracy protection), MarqFolio (trademark portfolio management), MarqLaw (legal services) and a Brand Intelligence Agent for natural-language brand-threat analytics. MarqVision operates a customer-facing "MarqAI API" — named as a component on its own public status page and described in its engineering blog as the "Action-Enabled API" behind the Marq AI Slack app — but publishes no public developer portal, API reference or machine-readable contract; programmatic access is arranged through a customer success manager or the demo waitlist.
image: https://cdn.prod.website-files.com/5e51f2cd33d368869635e146/68c77f858e19fe35fee2eb73_favicon_gradient.png
layout: provider
modified: '2026-08-25'
name: MarqVision
nav: Providers
network: true
overview: 'MarqVision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Brand Protection, Intellectual Property, Anti-Counterfeiting, Trademarks, and Content Protection.


  MarqVision''s developer surface includes engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: MarqVision Plans Pricing
  plan_count: 0
  slug: marqvision-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: MarqVision Rate Limits
  slug: marqvision-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 18.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 18.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marqvision/marqvision-2026-09-02T150435.png
security:
- kind: domain-security
  name: MarqVision Domain Security
  slug: marqvision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MarqVision Trust Center
  slug: marqvision-trust-center
  summary_line: SOC 2 Type II
slug: marqvision
tags:
- Brand Protection
- Intellectual Property
- Anti-Counterfeiting
- Trademarks
- Content Protection
- E-Commerce
- Artificial Intelligence
- Trust and Safety
- Enforcement
- Company
website: https://www.marqvision.com/
---
