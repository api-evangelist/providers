---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ripe Insurance Agentic Access
  operation_count: 16
  slug: ripe-insurance-agentic-access
  summary_line: 16 operations
api_count: 2
apis:
- baseURL: https://www.ripeinsurance.co.uk/umbraco/delivery/api/v2
  baseurl_source: declared
  description: The Content API from Ripe Insurance — 8 operation(s) for content.
  name: Ripe Insurance Content API
  slug: ripe-insurance-content-api
- baseURL: https://www.ripeinsurance.co.uk/umbraco/delivery/api/v2
  baseurl_source: declared
  description: The Media API from Ripe Insurance — 8 operation(s) for media.
  name: Ripe Insurance Media API
  slug: ripe-insurance-media-api
artifact_total: 11
collections:
- collection_type: open
  name: Umbraco Delivery API
  slug: open-ripe-insurance-cycleplan-content-delivery
- collection_type: open
  name: Umbraco Delivery API
  slug: open-ripe-insurance-umbraco-content-delivery
common:
- group: other
  href: https://artifacts.apis.io/ripe-insurance/overlays/ripe-insurance-umbraco-content-delivery-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripe-insurance-umbraco-content-delivery-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ripe-insurance/overlays/ripe-insurance-cycleplan-content-delivery-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripe-insurance-cycleplan-content-delivery-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ripe-insurance/agentic-access/ripe-insurance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ripe-insurance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ripe-insurance/security/ripe-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripe-insurance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ripe-insurance/authentication/ripe-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ripe-insurance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ripe-insurance/scopes/ripe-insurance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ripe-insurance-scopes.yml
- group: design
  href: https://artifacts.apis.io/ripe-insurance/conventions/ripe-insurance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ripe-insurance-conventions.yml
- group: design
  href: https://artifacts.apis.io/ripe-insurance/conformance/ripe-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ripe-insurance-conformance.yml
- group: design
  href: https://artifacts.apis.io/ripe-insurance/lifecycle/ripe-insurance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ripe-insurance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ripe-insurance/errors/ripe-insurance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ripe-insurance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ripe-insurance/data-model/ripe-insurance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ripe-insurance-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ripe-insurance/well-known/ripe-insurance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ripe-insurance-well-known.yml
- group: build
  href: https://artifacts.apis.io/ripe-insurance/packages/ripe-insurance-packages.yml
  title: ''
  type: Packages
  url: packages/ripe-insurance-packages.yml
- group: agent
  href: https://artifacts.apis.io/ripe-insurance/llms/ripe-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripe-insurance-llms.txt
- group: agent
  href: https://artifacts.apis.io/ripe-insurance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ripe-insurance/mcp/ripe-insurance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ripe-insurance-mcp.yml
- group: build
  href: https://artifacts.apis.io/ripe-insurance/mcp/ripe-insurance-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ripe-insurance-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/ripe-insurance/well-known/ripe-insurance-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/ripe-insurance-openid-configuration.json
- group: company
  title: ''
  type: Website
  url: https://www.ripeinsurance.co.uk/
- group: company
  title: ''
  type: CorporateWebsite
  url: https://www.ripethinking.co.uk/
- group: company
  title: ''
  type: Partners
  url: https://www.ripethinking.co.uk/partner-with-us/
- group: other
  title: ''
  type: Technology
  url: https://www.ripethinking.co.uk/technology/
- group: company
  title: ''
  type: About
  url: https://www.ripeinsurance.co.uk/about/
- group: operate
  title: ''
  type: Support
  url: https://www.ripeinsurance.co.uk/help-and-support/
- group: other
  title: ''
  type: Claims
  url: https://www.ripeinsurance.co.uk/how-to-claim/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ripeinsurance.co.uk/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ripeinsurance.co.uk/privacy-policy/
- group: company
  title: ''
  type: News
  url: https://www.ripethinking.co.uk/news/
- group: company
  title: ''
  type: Blog
  url: https://www.ripeinsurance.co.uk/motorhome-insurance/blog/
- group: start
  title: ''
  type: Login
  url: https://www.ripeinsurance.co.uk/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RipeThinking
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/ripe-insurance
- group: other
  title: ''
  type: OpenIDConnectDiscovery
  url: https://www.ripeinsurance.co.uk/.well-known/openid-configuration
- group: commercial
  href: https://artifacts.apis.io/ripe-insurance/terms/ripe-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ripe-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ripe-insurance/privacy/ripe-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ripe-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ripe-insurance/eligibility/ripe-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ripe-insurance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ripe-insurance/data-license/ripe-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ripe-insurance-data-license.yml
created: '2026-07-25'
description: Ripe Insurance Services Limited, trading as Ripe and part of Ripe Thinking Limited, is a Stockport-based United Kingdom digital Managing General Agent and specialist insurance intermediary authorised and regulated by the Financial Conduct Authority (FRN 313411). Founded in 1997 and majority-backed by Aquiline Capital Partners, Ripe underwrites and distributes niche personal and small-commercial lines direct to consumers through its own brands — Cycleplan, Golf Care, Insure4Boats, Insure4Sport and Ripe Caravans — covering caravans and motorhomes, park homes and holiday homes, photography and music equipment, valuables, shooting, golf, cycling, boats, over 400 sports, personal trainers, hair and beauty businesses, clubs and leisure organisations, and small business. It reports more than 400,000 policyholders. Ripe's API posture is honestly assessed as partner-gated with no public developer surface — there is no developer portal, no self-serve API programme, no published quote,
  bind, issue or FNOL API, and no ACORD reference anywhere on its estate. Its in-house platform is marketed as flexible and fast to integrate, but partnering is a business-development contact form on ripethinking.co.uk rather than a technical onboarding path. The only anonymously reachable, machine-readable API surface across the Ripe brand estate is the Umbraco CMS Content Delivery API that ships with its .NET content management system — read-only content and media, incidental infrastructure rather than an insurance product API. Its April 2026 Cycleplan ChatGPT app delivers real-time cycling quotes conversationally, but is a first-party consumer channel with no published API, MCP server, or spec.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Ripe Insurance
nav: Providers
network: true
overview: 'Ripe Insurance publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Content API and Media API. Tagged areas include Insurance, United Kingdom, Insurtech, Managing General Agent, and Specialist Insurance.


  The Ripe Insurance catalog on APIs.io includes 1 Spectral governance ruleset.


  Ripe Insurance''s developer surface includes authentication, support, product news, engineering blog, and 33 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Ripe Insurance API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: ripe-insurance-rules
scopes:
- name: Ripe Insurance Scopes
  scope_count: 2
  slug: ripe-insurance-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 16.6
      score: 26.2
      weight: 0.15
    base: 40.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.92
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 18.2
    contract_quality: 42.7
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ripe-insurance/ripe-insurance-2026-09-02T153839.png
security:
- kind: authentication
  name: Ripe Insurance Authentication
  slug: ripe-insurance-authentication
  summary_line: none/apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Ripe Insurance Domain Security
  slug: ripe-insurance-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Read Ripe brand website content
  slug: ripe-insurance-read-brand-content
  url: https://artifacts.apis.io/ripe-insurance/skills/ripe-insurance-read-brand-content.md
- name: Read Ripe brand media assets
  slug: ripe-insurance-read-brand-media
  url: https://artifacts.apis.io/ripe-insurance/skills/ripe-insurance-read-brand-media.md
slug: ripe-insurance
tags:
- Insurance
- United Kingdom
- Insurtech
- Managing General Agent
- Specialist Insurance
- Personal Lines
- Small Business Insurance
- Underwriting
- Direct to Consumer
- Brokerage
website: https://www.ripeinsurance.co.uk/
---
