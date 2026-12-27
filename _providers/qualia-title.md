---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: 'Place title and escrow orders programmatically (into Qualia Core or to third-party systems) and track their status through the closing lifecycle. Modeled from Qualia''s public description of push/pull '
  name: Qualia Title Orders API
  slug: qualia-title-orders-api
- description: Send and receive closing documents attached to an order - upload, retrieve, and share files across the parties on a file. Modeled from Qualia's stated document exchange capability; concrete operations
  name: Qualia Documents API
  slug: qualia-title-documents-api
- description: Send and receive messages tied to an order or transaction, powering client communication and status notifications alongside Qualia Connect. Modeled from Qualia's public messaging capability. endpoints
  name: Qualia Messages API
  slug: qualia-title-messages-api
- description: Pull contact and party data for the files on an account - the people and organizations attached to a closing - to sync with CRM systems and build custom notifications. Modeled from Qualia's stated con
  name: Qualia Contacts and Parties API
  slug: qualia-title-contacts-api
- description: Pull accounting and escrow data across files for custom reporting and executive-level performance dashboards, and to connect Qualia to accounting platforms (e.g. NetSuite) and BI tools. Modeled from Q
  name: Qualia Accounting and Escrow API
  slug: qualia-title-accounting-api
- description: Programmatic access to Qualia's national network of technology-enabled independent title agents and Marketplace vendors, letting businesses without internal title operations place and route orders dig
  name: Qualia Connect and Marketplace API
  slug: qualia-title-marketplace-api
- description: The Qualia API is a read-write GraphQL API over the Qualia title, escrow and closing platform. It lets partner organizations place title orders into Qualia Core or Connect (or route them to third-part
  name: Qualia API
  slug: qualia-api
artifact_total: 13
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qualia.com/qualia-api/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.qualia.com/feed/
- group: auth
  href: https://artifacts.apis.io/qualia-title/security/qualia-title-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qualia-title-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qualia-title/security/qualia-title-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qualia-title-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qualia-title/security/qualia-title-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualia-title-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qualiasoftware
- group: company
  title: ''
  type: Website
  url: https://www.qualia.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.qualia.com/qualia-api/
- group: learn
  title: ''
  type: LearningResources
  url: https://learn.qualia.com/api-u
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qualia.com/api-terms/
- group: commercial
  href: https://artifacts.apis.io/qualia-title/plans/qualia-title-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qualia-title-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qualia-title/rate-limits/qualia-title-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qualia-title-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.qualia.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qualialabs
- group: auth
  href: https://artifacts.apis.io/qualia-title/authentication/qualia-title-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qualia-title-authentication.yml
- group: agent
  href: https://artifacts.apis.io/qualia-title/well-known/qualia-title-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qualia-title-well-known.yml
- group: auth
  href: https://artifacts.apis.io/qualia-title/well-known/qualia-title-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qualia-title-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.qualia.com/.well-known/security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.qualia.com/trust/
- group: design
  href: https://artifacts.apis.io/qualia-title/lifecycle/qualia-title-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qualia-title-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qualia.com/
- group: operate
  href: https://artifacts.apis.io/qualia-title/lifecycle/qualia-title-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/qualia-title-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/qualia-title/llms/qualia-title-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qualia-title-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qualia.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/qualia-title/terms/qualia-title-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qualia-title-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qualia-title/privacy/qualia-title-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qualia-title-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qualia-title/compliance/qualia-title-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qualia-title-compliance.yml
created: '2026-07-04'
description: Qualia is a digital real estate closing platform for the title, escrow, and settlement industry, connecting title agents, lenders, real estate agents, and homebuyers on a single system for managing closings end to end. The Qualia API is an enterprise-grade, cloud-based GraphQL read-write API with a developer hub and sandbox. It lets real estate businesses and PropTech companies place and track title orders, send and receive messages and documents, and pull order, accounting, and contact data for custom reporting and to connect accounting, CRM, and BI systems. Access is partner-gated behind a secure authorization framework (capability gates, authorized organizations, HTTP authentication, and rate limiting); Qualia does not publish an open, unauthenticated developer portal, so the API areas below are modeled from Qualia's public product and press material rather than from a public GraphQL schema.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qualia-title.png
layout: provider
modified: '2026-10-06'
name: Qualia
nav: Providers
network: true
overview: 'Qualia is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Title Insurance, Escrow, Real Estate, Closing, and Settlement.


  Qualia''s developer surface includes pricing, documentation, engineering blog, authentication, and 23 more developer resources.'
plans:
- name: Qualia Plans Pricing
  plan_count: 1
  slug: qualia-title-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Qualia Rate Limits
  slug: qualia-title-rate-limits
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 16.6
      score: 28.8
      weight: 0.15
    base: 33.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 82.1
    operational_transparency: 54.8
  previous_composite: 35.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qualia-title/qualia-title-2026-09-02T152559.png
security:
- kind: authentication
  name: Qualia Authentication
  slug: qualia-title-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qualia Domain Security
  slug: qualia-title-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Qualia Vulnerability Disclosure
  slug: qualia-title-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Qualia Trust Center
  slug: qualia-title-trust-center
  summary_line: SOC 2, ISO 27001
slug: qualia-title
tags:
- Title Insurance
- Escrow
- Real Estate
- Closing
- Settlement
- PropTech
- GraphQL
website: https://www.qualia.com
---
