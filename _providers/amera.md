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
api_count: 1
apis:
- description: Amera provides a healthcare claims processing API, but the developer documentation requires authentication and the OpenAPI spec is not publicly accessible.
  name: Amera API
  slug: amera-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/amera/hosts/amera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amera-hosts.yml
- group: build
  href: https://artifacts.apis.io/amera/integrations/amera-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amera-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amerahealthsolutions.com/
- group: auth
  href: https://artifacts.apis.io/amera/security/amera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amerahealthsolutions.com/
- group: company
  title: ''
  type: About
  url: https://www.amerahealthsolutions.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.amerahealthsolutions.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.amerahealthsolutions.com/contact-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.amerahealthsolutions.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amerahealthsolutions.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amerahealthsolutions.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/amera/terms/amera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amera/privacy/amera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amera-privacy-policy.yml
coverage:
  detail: Developer docs require login to view API reference and OpenAPI spec, returning 401 for graphql and mcp endpoints.
  evidence:
  - status: 401
    url: https://docs.amerahealthsolutions.com/api/graphql
  - status: 401
    url: https://docs.amerahealthsolutions.com/api/mcp
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Amera (Amera Health Solutions) is a Seattle-based, Y Combinator (Fall 2025) healthcare technology company that automates claims processing workflows for health insurance payers, third-party administrators (TPAs), and self-insured employers. Its normalization engine ingests messy claim inputs from any source — EDI, PDFs, paper, fax, and proprietary/non-standard formats — and turns them into adjudication-ready, structured data that plugs into existing claims cores via API, EDI, or SFTP. The platform automates validation, reconciliation, stop-loss reporting, and real-time visibility and analytics, reducing plan administration costs and cutting carrier submission times from weeks to minutes while keeping full audit trails and HIPAA compliance. Founded in 2025 by Louise Tanski and Deep Kapur (both formerly of Rupa Health), Amera already works with payers and plan administrators representing roughly 100,000 members. This profile is maintained by the API Evangelist network; Amera does
  not yet publish a public developer portal or API specification.
image: https://framerusercontent.com/images/DHBrFj7ppZJ8b7jj1IpdX7szSE.png
layout: provider
modified: '2026-07-17'
name: Amera
nav: Providers
network: true
overview: 'Amera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, Claims Processing, and Insurance.


  Amera''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 16.6
      score: 9.8
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amera/amera-2026-07-25T200037.png
security:
- kind: domain-security
  name: Amera Domain Security
  slug: amera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: amera
tags:
- Company
- Healthcare
- Health Insurance
- Claims Processing
- Insurance
- Automation
- Artificial Intelligence
- HIPAA
- Y Combinator
website: https://www.amerahealthsolutions.com/
---
