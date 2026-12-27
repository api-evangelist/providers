---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Qwilt Agentic Access
  operation_count: 22
  slug: qwilt-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 3
apis:
- baseURL: https://cert-manager.cqloud.com
  baseurl_source: contract
  description: Certificate templates for Qwilt-managed CSR workflows
  name: Qwilt Certificate Templates API
  slug: qwilt-certificate-templates-api
- baseURL: https://cert-manager.cqloud.com
  baseurl_source: contract
  description: TLS certificates
  name: Qwilt Certificates API
  slug: qwilt-certificates-api
- baseURL: https://media-sites.cqloud.com
  baseurl_source: declared
  description: Qwilt CDN egress IP addresses for origin allow-listing
  name: Qwilt Origin Allow List API
  slug: qwilt-origin-allow-list-api
- baseURL: https://media-sites.cqloud.com
  baseurl_source: declared
  description: Publish, un-publish, republish and cancel operations
  name: Qwilt Publishing Operations API
  slug: qwilt-publishing-operations-api
- baseURL: https://media-sites.cqloud.com
  baseurl_source: declared
  description: Versioned site configuration revisions
  name: Qwilt Site Configurations API
  slug: qwilt-site-configurations-api
- baseURL: https://media-sites.cqloud.com
  baseurl_source: declared
  description: CDN media-delivery site objects
  name: Qwilt Sites API
  slug: qwilt-sites-api
artifact_total: 19
collections:
- collection_type: open
  name: Qwilt CDN Certificate Manager Certificate Templates API
  slug: open-qwilt-certificate-templates-api
- collection_type: open
  name: Qwilt CDN Certificate Manager Certificate Templates Certificates API
  slug: open-qwilt-certificates-api
- collection_type: open
  name: Qwilt CDN Certificate Manager Certificate Templates Origin Allow List API
  slug: open-qwilt-origin-allow-list-api
- collection_type: open
  name: Qwilt CDN Certificate Manager Certificate Templates Publishing Operations API
  slug: open-qwilt-publishing-operations-api
- collection_type: open
  name: Qwilt CDN Certificate Manager Certificate Templates Site Configurations API
  slug: open-qwilt-site-configurations-api
- collection_type: open
  name: Qwilt CDN Certificate Manager Certificate Templates Sites API
  slug: open-qwilt-sites-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://qwilt.com/feed/
- group: other
  href: https://artifacts.apis.io/qwilt/overlays/qwilt-certificate-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qwilt-certificate-manager-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.qwilt.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qc-services.cqloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qwilt.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.qwilt.cqloud.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qwilt.com/docs/quick-start-md
- group: start
  title: ''
  type: Login
  url: https://qc-services.cqloud.com/
- group: operate
  title: ''
  type: Support
  url: https://qwilt.com/support/
- group: company
  title: ''
  type: Blog
  url: https://qwilt.com/resources/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Qwilt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qwilt.com/qwilt-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qwilt.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://qwilt.com/compliance/
- group: operate
  href: https://artifacts.apis.io/qwilt/changelog/qwilt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qwilt-changelog.yml
- group: auth
  href: https://artifacts.apis.io/qwilt/authentication/qwilt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qwilt-authentication.yml
- group: design
  href: https://artifacts.apis.io/qwilt/conventions/qwilt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qwilt-conventions.yml
- group: design
  href: https://artifacts.apis.io/qwilt/lifecycle/qwilt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qwilt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qwilt/conformance/qwilt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qwilt-conformance.yml
- group: design
  href: https://artifacts.apis.io/qwilt/errors/qwilt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qwilt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qwilt/data-model/qwilt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qwilt-data-model.yml
- group: build
  href: https://artifacts.apis.io/qwilt/packages/qwilt-packages.yml
  title: ''
  type: Packages
  url: packages/qwilt-packages.yml
- group: build
  href: https://artifacts.apis.io/qwilt/packages/qwilt-packages.yml
  title: ''
  type: SDKs
  url: packages/qwilt-packages.yml
- group: build
  href: https://artifacts.apis.io/qwilt/cli/qwilt-cli.yml
  title: ''
  type: CLI
  url: cli/qwilt-cli.yml
- group: agent
  href: https://artifacts.apis.io/qwilt/mcp/qwilt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/qwilt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qwilt/llms/qwilt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qwilt-llms.txt
- group: agent
  href: https://artifacts.apis.io/qwilt/well-known/qwilt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qwilt-well-known.yml
- group: agent
  href: https://artifacts.apis.io/qwilt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/qwilt/agentic-access/qwilt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qwilt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qwilt/security/qwilt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qwilt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qwilt/security/qwilt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qwilt-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/qwilt/terms/qwilt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qwilt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qwilt/privacy/qwilt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qwilt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qwilt/compliance/qwilt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qwilt-compliance.yml
- group: other
  href: https://artifacts.apis.io/qwilt/eligibility/qwilt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qwilt-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/qwilt/data-license/qwilt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qwilt-data-license.yml
created: '2026-07-17'
description: Qwilt operates a global content delivery network built on the Open Edge Cloud — a true edge cloud with thousands of deeply embedded caching nodes inside service-provider networks — for OTT video streaming, low-latency live, gaming, and software delivery. Qwilt exposes programmatic control of its CDN through the Sites API (media-delivery site objects, versioned configurations, and publish/un-publish operations), the Certificate Manager API (TLS certificates and Qwilt-managed CSR workflows), the Origin Allow List API, plus Delivery Reports and Keys Manager APIs. Automation is available via the official Qwilt Terraform provider and the qctl command-line interface. Authentication uses QC Services API keys (Viewer/Editor) sent as an X-API-KEY Authorization header, or a username/password bearer token.
image: https://qwilt.com/wp-content/themes/qwilt/resources/img/favicons/favicon-196x196.png
layout: provider
modified: '2026-10-06'
name: Qwilt
nav: Providers
network: true
overview: 'Qwilt publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Certificate Templates API, Certificates API, Origin Allow List API, and 3 more. Tagged areas include Company, Media, CDN, Edge Computing, and Video Streaming.


  The Qwilt catalog on APIs.io includes 1 Spectral governance ruleset.


  Qwilt''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 29 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Qwilt API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 2
  slug: qwilt-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.94
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 18.0
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qwilt/qwilt-2026-09-02T152731.png
security:
- kind: authentication
  name: Qwilt Authentication
  slug: qwilt-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Qwilt Domain Security
  slug: qwilt-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Qwilt Trust Center
  slug: qwilt-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
skill_count: 2
skills:
- name: Attach a TLS certificate to a Qwilt CDN site
  slug: qwilt-attach-tls-certificate
  url: https://artifacts.apis.io/qwilt/skills/qwilt-attach-tls-certificate.md
- name: Provision and publish a Qwilt CDN site
  slug: qwilt-provision-and-publish-site
  url: https://artifacts.apis.io/qwilt/skills/qwilt-provision-and-publish-site.md
slug: qwilt
tags:
- Company
- Media
- CDN
- Edge Computing
- Video Streaming
- Open Caching
- Media Delivery
- Certificates
- Infrastructure
website: https://www.qwilt.com
---
