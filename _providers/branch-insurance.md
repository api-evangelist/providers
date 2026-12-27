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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Branch's Quote to Bind GraphQL API exposes everything an affinity partner needs to go from initial quote to final purchase of Branch home + auto (and optional umbrella) insurance without leaving their
  name: Branch Quote to Bind API
  slug: branch-quote-to-bind-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/branch-insurance/security/branch-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/branch-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ourbranch.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.v2.api.ourbranch.com/
- group: start
  title: ''
  type: Signup
  url: https://www.ourbranch.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.v2.api.ourbranch.com/
- group: start
  title: ''
  type: Sandbox
  url: https://studio.apollographql.com/public/Branch-Quote-to-Bind-Staging/explorer?variant=current
- group: company
  title: ''
  type: About
  url: https://www.ourbranch.com/s/about
- group: company
  title: ''
  type: Press
  url: https://www.ourbranch.com/s/press
- group: company
  title: ''
  type: Blog
  url: https://www.ourbranch.com/s/blog
- group: company
  title: ''
  type: Careers
  url: https://www.ourbranch.com/s/careers
- group: other
  title: ''
  type: Claims
  url: https://www.ourbranch.com/s/claims
- group: other
  title: ''
  type: AvailableStates
  url: https://www.ourbranch.com/s/available-states
- group: operate
  title: ''
  type: CommunityPledge
  url: https://www.ourbranch.com/s/community-pledge
- group: operate
  title: ''
  type: CommunityDiscount
  url: https://www.ourbranch.com/s/my-community-discount
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ourbranch.com/s/blog/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ourbranch.com/s/blog/terms-of-use
- group: company
  title: Partner with Branch
  type: Partner
  url: https://www.ourbranch.com/s/blog/partner_with_branch
- group: docs
  title: Branch Insurance Exchange (reciprocal carrier)
  type: Documentation
  url: https://www.ourbranch.com/s/blog/branch_insurance_exchange
- group: operate
  title: Branch API support
  type: Support
  url: mailto:api@ourbranch.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ourbranch
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ourbranch
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OurBranch
- group: commercial
  href: https://artifacts.apis.io/branch-insurance/terms/branch-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/branch-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/branch-insurance/privacy/branch-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/branch-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/branch-insurance/eligibility/branch-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/branch-insurance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/branch-insurance/ai-preferences/branch-insurance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/branch-insurance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/branch-insurance/data-license/branch-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/branch-insurance-data-license.yml
created: '2026-05-25'
description: Branch is a Columbus, Ohio insurtech that bundles home and auto insurance (with optional umbrella coverage) and issues policies in seconds from just a name and address. The company operates as Branch Insurance Exchange, a reciprocal insurer, plus the managing General Branch Agency / Branch Financial, Inc. holding company, and originally targeted direct-to-consumer customers with a quote-and-bind flow that prefills rating data from public sources. Branch raised a $147M Series C at a $1.05B valuation in 2022 (Weatherford Capital, Acrew Capital, Anthemis, Cherry Creek Holdings, Greycroft, HSCM Bermuda, AmFam Ventures, others), partnered with SimpliSafe (home security bundle) and ADT, and runs an embedded "Quote to Bind" GraphQL API used by affinity partners (mortgage originators, lenders, aggregators) to embed home + auto quotes inside their own apps. The Quote to Bind v2 GraphQL API (https://docs.v2.api.ourbranch.com) exposes requestQuoteV2, recalculateQuoteV2, addCar, addDriver,
  requestBind, getOffer, enhancedGetOffer, getBoundPoliciesByOfferId, getPolicyDocuments, and getOfferPDF, plus optional webhook / SFTP / S3 postbacks for bind and document-signed events. Partners authenticate with an API key in the Authorization header and an x-affinity-code header when responsible for multiple agencies, and may either run the whole flow via the API or hand customers off to ourbranch.com / staff.ourbranch.com for customize / review / checkout / sign-documents steps. A staging endpoint at https://staging.v2.api.ourbranch.com mirrors production with shared test users and payment methods. Branch operates in roughly two dozen US states including Ohio, Texas, Illinois, Arizona, Missouri, and others, and emphasises community-discount pricing, a community pledge / giveback program, and B Corp certification (2023). There is no public OpenAPI specification — the API is GraphQL-only and the schema is browsable on Apollo Studio (studio.apollographql.com/public/Branch-Quote-to-Bind-Staging)
  with an API key.
graphqls:
- description: Branch's Quote to Bind GraphQL API exposes everything an affinity partner needs to go from initial quote to final purchase of Branch home + auto (and optional umbrella) insurance without leaving their
  name: Branch GraphQL API
  slug: branch-insurance-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/branch-insurance.png
layout: provider
modified: '2026-05-25'
name: Branch
nav: Providers
network: true
overview: 'Branch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Home Insurance, Auto Insurance, Umbrella Insurance, and Bundled Insurance.


  Branch''s developer surface includes developer portal, signup flow, getting-started guide, sandbox, engineering blog, documentation, support, and 20 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 16.6
      score: 13.7
      weight: 0.15
    base: 25.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 67.9
    operational_transparency: 8.3
  previous_composite: 25.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/branch-insurance/branch-insurance-2026-06-20T173630.png
security:
- kind: domain-security
  name: Branch Domain Security
  slug: branch-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: branch-insurance
tags:
- Insurance
- Home Insurance
- Auto Insurance
- Umbrella Insurance
- Bundled Insurance
- Insurtech
- Reciprocal Exchange
- Embedded Insurance
- Quote to Bind
- GraphQL
- Partner API
- Affinity
- Mortgage
- Columbus Ohio
- Renters Insurance
website: https://www.ourbranch.com/
---
