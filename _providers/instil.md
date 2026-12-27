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
  href: https://artifacts.apis.io/instil/security/instil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.instil.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.instil.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instil.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instil.io/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.instil.io/get-demo-crm
- group: start
  title: ''
  type: Login
  url: https://app.instil.io/
- group: company
  title: ''
  type: About
  url: https://www.instil.io/about-us
- group: company
  title: ''
  type: BlogFeeds
  url: https://blog.instil.io/rss.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weareinstil/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/weareinstil
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/weareinstil
- group: agent
  href: https://artifacts.apis.io/instil/llms/instil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instil-llms.txt
- group: build
  href: https://artifacts.apis.io/instil/packages/instil-packages.yml
  title: ''
  type: Packages
  url: packages/instil-packages.yml
- group: commercial
  href: https://artifacts.apis.io/instil/plans/instil-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instil-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/instil/lifecycle/instil-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instil-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/instil/terms/instil-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instil-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instil/privacy/instil-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instil-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instil/eligibility/instil-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instil-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/instil/data-license/instil-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instil-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: 'Instil ships only an end-user nonprofit CRM: www.instil.io has no /developers, /api, /integrations or /pricing page and no such URL in its sitemap, and the one API host it operates, api.instil.io, is the private AWS API Gateway backend for app.instil.io that answers 404 {"message":"Not Found"} on every OpenAPI, GraphQL, MCP and .well-known discovery path.'
  evidence:
  - status: 404
    url: https://api.instil.io/openapi.json
  - status: 404
    url: https://api.instil.io/graphql
  - status: 404
    url: https://www.instil.io/developers
  - status: 404
    url: https://www.instil.io/pricing
  - status: 404
    url: https://www.instil.io/.well-known/agent-card.json
  - status: 0
    url: https://docs.instil.io/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Instil is a purpose-built fundraising CRM and revenue-intelligence platform for nonprofit organizations, built for major-gifts and development teams. It manages the full donor lifecycle across major gifts, capital campaigns, planned giving, grant tracking, and moves management, and layers AI on top with One-Click Briefings that assemble a constituent's giving history and contact record on demand and Voice AI Logging that transcribes calls and writes interactions back to Instil or Salesforce. Instil connects to the nonprofit tech stack through Salesforce, Stripe, Classy, Mailchimp, Constant Contact, Eventbrite, Google, Outlook, and Zapier. It is backed by Threshold Ventures. No public developer API, documentation, or SDKs are published at this time; integrations are delivered through packaged connectors and Zapier.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instil.png
layout: provider
modified: '2026-08-14'
name: Instil
nav: Providers
network: true
overview: 'Instil is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Non-Profit, CRM, and Fundraising.


  Instil''s developer surface includes engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: Instil Plans Pricing
  plan_count: 0
  slug: instil-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instil/instil-2026-07-25T222615.png
security:
- kind: domain-security
  name: Instil Domain Security
  slug: instil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instil
tags:
- Company
- Software-as-a-Service
- Non-Profit
- CRM
- Fundraising
- Donor Management
- Philanthropy
- Revenue Intelligence
website: https://www.instil.io/
---
