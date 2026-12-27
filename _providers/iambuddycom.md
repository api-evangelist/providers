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
    mcp_server: documented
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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.buddy.insure/buddy-blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.buddy.insure/feed
- group: auth
  href: https://artifacts.apis.io/iambuddycom/security/iambuddycom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iambuddycom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buddy.insure/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://my.buddy.insure
- group: start
  title: ''
  type: Login
  url: https://my.buddy.insure
- group: operate
  title: ''
  type: Support
  url: https://buddyinsure.atlassian.net/servicedesk/customer/portals
- group: company
  title: ''
  type: Blog
  url: https://buddy.insure/buddy-blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buddy.insure/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buddy.insure/privacy
- group: company
  title: ''
  type: About
  url: https://buddy.insure/about
- group: commercial
  title: ''
  type: Licenses
  url: https://buddy.insure/licenses
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/buddyinsurance
- group: agent
  href: https://artifacts.apis.io/iambuddycom/mcp/iambuddycom-mcp.yml
  title: Buddy MCP
  type: MCPServer
  url: mcp/iambuddycom-mcp.yml
- group: design
  href: https://artifacts.apis.io/iambuddycom/conformance/iambuddycom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iambuddycom-conformance.yml
- group: auth
  href: https://artifacts.apis.io/iambuddycom/conformance/iambuddycom-conformance.yml
  title: ''
  type: Compliance
  url: conformance/iambuddycom-conformance.yml
- group: design
  href: https://artifacts.apis.io/iambuddycom/components/iambuddycom-components.yml
  title: ''
  type: Components
  url: components/iambuddycom-components.yml
- group: agent
  href: https://artifacts.apis.io/iambuddycom/llms/iambuddycom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iambuddycom-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.buddy.insure/
- group: company
  title: ''
  type: Website
  url: https://www.buddy.insure/
- group: docs
  title: ''
  type: Documentation
  url: https://www.buddy.insure/terms
- group: commercial
  href: https://artifacts.apis.io/iambuddycom/terms/iambuddycom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iambuddycom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iambuddycom/privacy/iambuddycom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iambuddycom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iambuddycom/eligibility/iambuddycom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iambuddycom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/iambuddycom/data-license/iambuddycom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iambuddycom-data-license.yml
created: '2026-07-17'
description: Buddy (iambuddy.com, now buddy.insure) is a digital insurance commerce platform that turns insurance product rules, pricing, and workflows into structured data via its Insurance Object Notation (ION) engine, so carriers, MGAs, brokers, and agents can sell P&C insurance online across direct, agent-assisted, embedded, and agentic channels without core-system changes. Its Offer Element embeddable checkout widget adds quote, apply, bind, and pay in a few lines of code, and Buddy MCP connects insurance products to AI assistants such as Claude for conversational selling. Founded by Charles Merritt and David Vogeleer in Richmond, Virginia, Buddy is licensed in all 50 states and is SOC 2 Type 2 and PCI DSS compliant, working with carriers including Allstate, Aon, W.R. Berkley, Chubb, Great American, and Starr.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iambuddycom.png
layout: provider
mcp_servers:
- description: Buddy MCP is built on the Model Context Protocol and gives any MCP-compatible AI assistant (e.g. Claude) access to indexed insurance products. The AI handles the conversation; Buddy's ION Engine handl
  name: Buddy MCP
  slug: buddy-mcp
modified: '2026-10-06'
name: iambuddy.com
nav: Providers
network: true
overview: 'iambuddy.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Embedded Insurance, and Insurance Commerce.


  iambuddy.com''s developer surface includes engineering blog, support, documentation, and 22 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 16.6
      score: 16.9
      weight: 0.15
    base: 22.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.21
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 22.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iambuddycom/iambuddycom-2026-07-25T221948.png
security:
- kind: domain-security
  name: iambuddy.com Domain Security
  slug: iambuddycom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iambuddycom
tags:
- Company
- Insurance
- Insurtech
- Embedded Insurance
- Insurance Commerce
- P&C Insurance
- MCP
- Payments
- Platform
- Digital Commerce
- Techstars
- Artificial Intelligence
website: https://buddy.insure/
---
