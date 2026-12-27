---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Digicert Agentic Access
  operation_count: 19
  slug: digicert-agentic-access
  summary_line: 19 operations · 9 acting · 1 human-in-the-loop
api_count: 9
apis:
- description: 'The DigiCert Report Library API allows users to create and manage custom reports for CertCentral certificate orders, domains, organizations, and account activity. Programmatically schedule, retrieve, '
  name: DigiCert Report Library API
  slug: digicert-report-library-api
- description: The DigiCert Discovery API enables scanning of internal and public-facing networks using sensors to find SSL/TLS certificates regardless of the issuing Certificate Authority. Use the API to manage sca
  name: DigiCert Discovery API
  slug: digicert-discovery-api
- description: The DigiCert Automation API allows configuration of automation profiles and management of automation activities for certificate lifecycle operations. Access all automation features available in CertCe
  name: DigiCert Automation API
  slug: digicert-automation-api
- description: The DigiCert Custom Reports API allows generation of customizable and comprehensive data sets by leveraging the powerful GraphQL query language. Build tailored reporting against CertCentral data sourc
  name: DigiCert Custom Reports API
  slug: digicert-custom-reports-api
- baseURL: https://www.digicert.com/services/v2
  baseurl_source: declared
  description: The Account API from Digicert — 4 operation(s) for account.
  name: Digicert Account API
  slug: digicert-account-api
- baseURL: https://www.digicert.com/services/v2
  baseurl_source: declared
  description: The Domain API from Digicert — 2 operation(s) for domain.
  name: Digicert Domain API
  slug: digicert-domain-api
- baseURL: https://www.digicert.com/services/v2
  baseurl_source: declared
  description: The Order API from Digicert — 6 operation(s) for order.
  name: Digicert Order API
  slug: digicert-order-api
- baseURL: https://www.digicert.com/services/v2
  baseurl_source: declared
  description: The Organization API from Digicert — 1 operation(s) for organization.
  name: Digicert Organization API
  slug: digicert-organization-api
- baseURL: https://www.digicert.com/services/v2
  baseurl_source: declared
  description: The User API from Digicert — 1 operation(s) for user.
  name: Digicert User API
  slug: digicert-user-api
artifact_total: 24
collections:
- collection_type: open
  name: DigiCert CertCentral Services Account API
  slug: open-digicert-account-api
- collection_type: open
  name: DigiCert CertCentral Services Account Domain API
  slug: open-digicert-domain-api
- collection_type: open
  name: DigiCert CertCentral Services Account Order API
  slug: open-digicert-order-api
- collection_type: open
  name: DigiCert CertCentral Services Account Organization API
  slug: open-digicert-organization-api
- collection_type: open
  name: DigiCert CertCentral Services Account User API
  slug: open-digicert-user-api
- collection_type: open
  name: DigiCert CertCentral Services API
  slug: open-digicert
common:
- group: commercial
  href: https://artifacts.apis.io/digicert/plans/digicert-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digicert-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/digicert/rate-limits/digicert-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/digicert-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/digicert/finops/digicert-finops.yml
  title: ''
  type: FinOps
  url: finops/digicert-finops.yml
- group: other
  href: https://artifacts.apis.io/digicert/capabilities/digicert-capability-edges.yml
  title: Digicert Business Capability Map
  type: CapabilityMap
  url: capabilities/digicert-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/digicert/agentic-access/digicert-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/digicert-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/digicert/security/digicert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digicert-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/digicert/authentication/digicert-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digicert-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/digicert-inc-
- group: other
  title: DigiCert Developer Portal
  type: Developer
  url: https://dev.digicert.com/
- group: docs
  title: DigiCert Documentation
  type: Documentation
  url: https://docs.digicert.com/
- group: operate
  title: DigiCert Knowledge Base
  type: Support
  url: https://knowledge.digicert.com/
- group: company
  title: DigiCert
  type: Website
  url: https://www.digicert.com/
- group: company
  title: DigiCert Blog
  type: Blog
  url: https://www.digicert.com/blog/
- group: commercial
  title: DigiCert Pricing
  type: Pricing
  url: https://www.digicert.com/tls-ssl/compare-certificates
- group: auth
  title: DigiCert Trust Center
  type: Security
  url: https://www.digicert.com/trust/
- group: operate
  title: DigiCert Status
  type: StatusPage
  url: https://status.digicert.com/
- group: commercial
  title: DigiCert Privacy Policy
  type: PrivacyPolicy
  url: https://www.digicert.com/legal-repository/privacy-policy
- group: commercial
  title: DigiCert Master Services Agreement
  type: TermsOfService
  url: https://www.digicert.com/legal-repository/master-services-agreement
- group: build
  title: DigiCert GitHub
  type: GitHub
  url: https://github.com/digicert
- group: operate
  title: DigiCert Changelog
  type: ChangeLog
  url: https://dev.digicert.com/en/changelog.html
- group: build
  title: ''
  type: Integrations
  url: https://www.digicert.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://dev.digicert.com/llms.txt
- group: other
  href: https://artifacts.apis.io/digicert/privacy/digicert-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digicert-privacy-policy.yml
created: '2025-01-08'
description: Digicert is a leading provider of digital security solutions, specializing in SSL/TLS certificates, PKI solutions, and website security. They help organizations of all sizes protect their websites, data, and communications from cyber threats by providing secure encryption and authentication services. Digicert's CertCentral platform exposes a suite of REST and GraphQL APIs for certificate lifecycle management, discovery, automation, and reporting.
finops:
- has_sources: false
  method: generated
  name: Digicert Finops
  primary_unit: request
  service_category: API
  slug: digicert-finops
  template: true
graphqls:
- description: The DigiCert Custom Reports API allows generation of customizable and comprehensive data sets by leveraging the powerful GraphQL query language. Build tailored reporting against CertCentral data sourc
  name: Digicert GraphQL API
  slug: digicert-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/digicert.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.digicert.com over HTTP; 26 tools listed.
  name: Digicert MCP Server
  slug: digicert
modified: '2026-05-19'
name: Digicert
nav: Providers
network: true
overview: 'Digicert is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Account API, Domain API, Order API, and 6 more. Tagged areas include Certificates, Encryption, PKI, SSL, and TLS.


  The Digicert catalog on APIs.io includes 1 Spectral governance ruleset.


  Digicert''s developer surface includes authentication, documentation, support, engineering blog, pricing, GitHub presence, changelog, and 16 more developer resources.'
plans:
- name: Digicert Plans Pricing
  plan_count: 3
  slug: digicert-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Digicert Rate Limits
  slug: digicert-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Digicert API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: digicert-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.6
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 50.0
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/digicert/digicert-2026-06-20T180019.png
security:
- kind: authentication
  name: Digicert Authentication
  slug: digicert-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Digicert Domain Security
  slug: digicert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digicert
tags:
- Certificates
- Encryption
- PKI
- SSL
- TLS
website: https://www.digicert.com/
---
