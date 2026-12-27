---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: First-party GraphQL router backing the Brigad talent (freelancer) app — talents, propositions/missions, onboarding, experiences, availabilities and billing. Endpoint is hardcoded in Brigad's own web S
  name: Brigad GraphQL (Talent app)
  slug: brigad-graphql-talent-app
- description: First-party GraphQL router backing the Brigad business/agent app — businesses, sites, missions, mission templates, network/contacts, invoices and payments. Endpoint is hardcoded in Brigad's own web SP
  name: Brigad GraphQL (Business app)
  slug: brigad-graphql-business-app
- description: First-party GraphQL router exposing Brigad's legacy monolith schema (382 queries, 501 mutations spanning both talent and business domains). Anonymous introspection is open. Undocumented internal app b
  name: Brigad GraphQL (Legacy monolith)
  slug: brigad-graphql-legacy-monolith
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.brigad.co/
- group: operate
  title: ''
  type: Support
  url: https://help.brigad.co/en/
- group: company
  title: ''
  type: Blog
  url: https://www.brigad.co/en-gb/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brigad.co/en-gb/business-service-fees
- group: start
  title: ''
  type: SignUp
  url: https://app.hsp.brigad.co/register
- group: start
  title: ''
  type: Login
  url: https://app.hsp.brigad.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brigad.co/en-gb/legal/general-conditions-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brigad.co/en-gb/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/brigad/security/brigad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brigad-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Brigad
- group: agent
  href: https://artifacts.apis.io/brigad/llms/brigad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brigad-llms.txt
- group: auth
  href: https://artifacts.apis.io/brigad/authentication/brigad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brigad-authentication.yml
- group: design
  href: https://artifacts.apis.io/brigad/conventions/brigad-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brigad-conventions.yml
- group: design
  href: https://artifacts.apis.io/brigad/data-model/brigad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brigad-data-model.yml
- group: agent
  href: https://artifacts.apis.io/brigad/mcp/brigad-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brigad-mcp.yml
- group: operate
  href: https://artifacts.apis.io/brigad/rate-limits/brigad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brigad-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brigad/plans/brigad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brigad-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/brigad/terms/brigad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brigad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brigad/privacy/brigad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brigad-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brigad/eligibility/brigad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brigad-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brigad/ai-preferences/brigad-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brigad-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brigad/data-license/brigad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brigad-data-license.yml
created: '2026-07-17'
description: Brigad is a French-founded staffing marketplace that connects verified, self-employed hospitality and healthcare professionals with businesses that need short-term cover. Founded in Paris in 2016 by Florent Malbranche, Jean Lebrument and Alexandre Rovetto, the platform pairs a talent app (for freelance chefs, waiters, bartenders, carers and nurses) with a business app (for restaurants, caterers, hotels, clinics, retirement homes and hospitals) and uses a matching algorithm to fill missions, often within hours. Brigad operates in France and the United Kingdom, has supported over 12,000 businesses and 23,000 independent professionals, and completed more than 300,000 missions. It is backed by Balderton Capital, Wendel, Serena and Square, having raised roughly €50 million to date. Brigad publishes no documented public developer API or developer program, but its web app is powered by first-party GraphQL routers on brigad.cloud (talent, business/agent and legacy schemas) whose anonymous
  introspection is open; those live SDLs are captured here as an undocumented internal contract, alongside the company identity and public web properties tracked for the API Evangelist network.
image: https://cdn.prod.website-files.com/650bff9b13318f3181a5cfbc/658043e5f20fc2fc6360d636_opengraph%20-%20EN.webp
layout: provider
modified: '2026-08-17'
name: Brigad
nav: Providers
network: true
overview: 'Brigad is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Marketplace, Hospitality, and Healthcare.


  Brigad''s developer surface includes support, engineering blog, pricing, signup flow, authentication, and 17 more developer resources.'
plans:
- name: Brigad Plans Pricing
  plan_count: 0
  slug: brigad-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Brigad Rate Limits
  slug: brigad-rate-limits
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 18.6
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 30.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brigad/brigad-2026-07-25T203819.png
security:
- kind: authentication
  name: Brigad Authentication
  slug: brigad-authentication
  summary_line: bearer-session · 1 scheme
- kind: domain-security
  name: Brigad Domain Security
  slug: brigad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brigad
tags:
- Company
- Staffing
- Marketplace
- Hospitality
- Healthcare
- Gig Economy
- Freelance
- Workforce
website: https://www.brigad.co/
---
