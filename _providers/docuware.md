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
- description: DocuWare provides a REST API documented at the developer portal.
  name: DocuWare REST API
  slug: docuware-rest-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/docuware/changelog/docuware-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/docuware-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://start.docuware.com/security
- group: design
  href: https://artifacts.apis.io/docuware/conformance/docuware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docuware-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docuware/llms/docuware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docuware-llms.txt
- group: auth
  href: https://artifacts.apis.io/docuware/well-known/docuware-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docuware-security.txt
- group: auth
  href: https://artifacts.apis.io/docuware/well-known/docuware-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docuware-security-security.txt
- group: auth
  href: https://artifacts.apis.io/docuware/well-known/docuware-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docuware-api-security.txt
- group: agent
  href: https://artifacts.apis.io/docuware/well-known/docuware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docuware-well-known.yml
- group: other
  href: https://artifacts.apis.io/docuware/hosts/docuware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docuware-hosts.yml
- group: other
  href: https://artifacts.apis.io/docuware/vendors/docuware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docuware-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://start.docuware.com/de/toshiba-tec-germany-imaging-systems-gmbh-docuware-partner-case-study
- group: operate
  title: ''
  type: Support
  url: https://support.docuware.com/en-US%2F
- group: auth
  title: ''
  type: Security
  url: https://start.docuware.com/security
- group: company
  title: ''
  type: Blog
  url: https://start.docuware.com/blog/document-management
- group: start
  title: ''
  type: GettingStarted
  url: https://start.docuware.com/de/blog/produkt/onboarding-f%C3%BCr-intelligent-indexing-3-tipps-f%C3%BCr-den-erfolgreichen-start
- group: docs
  title: ''
  type: Documentation
  url: https://developer.docuware.com/
- group: auth
  href: https://artifacts.apis.io/docuware/security/docuware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/docuware-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/docuware/security/docuware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docuware-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docuware/security/docuware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docuware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://start.docuware.com
- group: other
  href: https://artifacts.apis.io/docuware/compliance/docuware-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docuware-compliance.yml
coverage:
  checked: '2026-10-15'
  detail: Developer portal provides HTML documentation but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://developer.docuware.com/rest/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: DocuWare provides cloud‑based document management and workflow automation solutions for businesses of all sizes. Its platform enables secure capture, storage, indexing, and retrieval of documents, along with advanced features like intelligent document processing, electronic signatures, and integration with popular enterprise applications. DocuWare helps organizations streamline processes, improve compliance, and enhance productivity through a scalable, SaaS‑delivered service.
layout: provider
modified: '2026-10-14'
name: DocuWare
nav: Providers
network: true
overview: 'DocuWare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Document Management, Workflow Automation, Intelligent Document Processing, Cloud, and Enterprise Content Management.


  DocuWare''s developer surface includes changelog, support, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 24.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docuware/docuware-2026-11-03T130905.png
security:
- kind: domain-security
  name: DocuWare Domain Security
  slug: docuware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DocuWare Vulnerability Disclosure
  slug: docuware-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: DocuWare Trust Center
  slug: docuware-trust-center
  summary_line: HIPAA, GDPR
slug: docuware
tags:
- Document Management
- Workflow Automation
- Intelligent Document Processing
- Cloud
- Enterprise Content Management
- Invoice Processing
- Secure Archiving
website: https://start.docuware.com
---
