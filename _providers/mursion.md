---
access_model:
  confidence: medium
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    markdown_negotiation: true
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mursion.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/mursion/security/mursion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mursion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mursion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.mursion.com/knowledge
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.mursion.com/knowledge
- group: operate
  title: ''
  type: Support
  url: https://support.mursion.com/knowledge/kb-tickets/new
- group: company
  title: ''
  type: Blog
  url: https://www.mursion.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MursionInc
- group: start
  title: ''
  type: Login
  url: https://www.mursion.com/log-in/
- group: start
  title: ''
  type: SignUp
  url: https://www.mursion.com/request-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mursion.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mursion.com/privacynotice/
- group: operate
  title: ''
  type: FAQ
  url: https://www.mursion.com/faq/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mursion.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.mursion.com/knowledge/mursion-release-notes
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/mursion_stock/
- group: auth
  href: https://artifacts.apis.io/mursion/authentication/mursion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mursion-authentication.yml
- group: design
  href: https://artifacts.apis.io/mursion/conformance/mursion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mursion-conformance.yml
- group: design
  href: https://artifacts.apis.io/mursion/conventions/mursion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mursion-conventions.yml
- group: operate
  href: https://artifacts.apis.io/mursion/changelog/mursion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mursion-changelog.yml
- group: design
  href: https://artifacts.apis.io/mursion/lifecycle/mursion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mursion-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/mursion/plans/mursion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mursion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mursion/rate-limits/mursion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mursion-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/mursion/packages/mursion-packages.yml
  title: ''
  type: Packages
  url: packages/mursion-packages.yml
- group: agent
  href: https://artifacts.apis.io/mursion/llms/mursion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mursion-llms.txt
- group: auth
  href: https://artifacts.apis.io/mursion/security/mursion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mursion-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/mursion/terms/mursion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mursion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mursion/privacy/mursion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mursion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mursion/compliance/mursion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mursion-compliance.yml
- group: other
  href: https://artifacts.apis.io/mursion/eligibility/mursion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mursion-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mursion/data-license/mursion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mursion-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Mursion ships only an end-user product — the browser-based Mursion Portal — and runs no developer program of any kind: no developer subdomain resolves, no API reference or spec is served on any Mursion host, and the AWS API Gateway behind the portal (apiaws.mursion.com) answers 403 "Missing Authentication Token" on every path including /openapi.json; the only integration Mursion documents publicly is SAML 2.0 / OpenID Connect single sign-on for customer IT teams.'
  evidence:
  - status: 403
    url: https://apiaws.mursion.com/openapi.json
  - status: 404
    url: https://www.mursion.com/openapi.json
  - status: 404
    url: https://www.mursion.com/llms.txt
  - status: 404
    url: https://www.mursion.com/.well-known/agent-card.json
  - status: 200
    url: https://support.mursion.com/knowledge/configuring-saml-2.0
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Mursion is an AI-powered immersive upskilling platform that trains workforce soft skills — leadership, customer service, sales, healthcare communication and difficult conversations — through simulated conversations with virtual avatars. Simulations run either human-powered (Mursion Live, where a certified Simulation Specialist puppets the avatar in real time) or AI-powered (Mursion On-Demand), and are delivered and administered through the Mursion Portal, a browser-based web application for scheduling, cohorts, pathways, session reports and learner analytics. Mursion publishes no public developer program, API reference or machine-readable contract; its documented integration surface is enterprise identity — SAML 2.0 and OpenID Connect single sign-on with just-in-time provisioning and team assignment via an IdP claim — documented in the customer-facing knowledge base for IT teams.
image: https://www.mursion.com/wp-content/uploads/2022/10/Mursion-Logo.svg
layout: provider
modified: '2026-10-06'
name: Mursion
nav: Providers
network: true
overview: 'Mursion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Learning and Development, Corporate Training, Simulation, and Immersive Learning.


  Mursion''s developer surface includes documentation, support, engineering blog, signup flow, FAQ, changelog, authentication, and 24 more developer resources.'
plans:
- name: Mursion Plans Pricing
  plan_count: 0
  slug: mursion-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Mursion Rate Limits
  slug: mursion-rate-limits
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 18.4
      score: 20.5
      weight: 0.15
    base: 23.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.31
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 24.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mursion/mursion-2026-09-02T150658.png
security:
- kind: authentication
  name: Mursion Authentication
  slug: mursion-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Mursion Domain Security
  slug: mursion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mursion Trust Center
  slug: mursion-trust-center
  summary_line: trust center published
slug: mursion
tags:
- Company
- Learning and Development
- Corporate Training
- Simulation
- Immersive Learning
- Artificial Intelligence
- Virtual Reality
- Education
- Human Resources
- Enterprise Software
website: https://www.mursion.com/
---
