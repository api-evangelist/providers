---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Smart DCC Agentic Access
  operation_count: 2
  slug: dcc-smart-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: The Sign API from Smart DCC — 1 operation(s) for sign.
  name: Smart DCC Sign API
  slug: dcc-smart-sign-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: The Verify API from Smart DCC — 1 operation(s) for verify.
  name: Smart DCC Verify API
  slug: dcc-smart-verify-api
artifact_total: 11
collections:
- collection_type: open
  name: DCC Boxed DUIS Signing Tool API
  slug: open-dcc-boxed-duis-signing-tool
common:
- group: other
  href: https://artifacts.apis.io/dcc-smart/overlays/dcc-smart-dcc-boxed-duis-signing-tool-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dcc-smart-dcc-boxed-duis-signing-tool-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dcc-smart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dcc-smart/mcp/dcc-smart-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dcc-smart-mcp.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SmartDCCInnovation/dccboxed-signing-tool/issues
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/SmartDCCInnovation/dccboxed-signing-tool/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/dcc-smart/agentic-access/dcc-smart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dcc-smart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dcc-smart/security/dcc-smart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dcc-smart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartdcc.co.uk/
- group: company
  title: ''
  type: About
  url: https://www.smartdcc.co.uk/about-dcc/
- group: operate
  title: ''
  type: Contact
  url: https://www.smartdcc.co.uk/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.smartdcc.co.uk/news-events/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SmartDCCInnovation
- group: docs
  title: ''
  type: Documentation
  url: https://www.smartdcc.co.uk/document-centre/
- group: start
  title: ''
  type: Onboarding
  url: https://www.smartdcc.co.uk/partner-with-the-dcc/
- group: docs
  title: ''
  type: Specification
  url: https://www.smartdcc.co.uk/media/d5kh4khf/dcc-user-interface-specification-v53-18-mar-2025.pdf
- group: docs
  title: ''
  type: Specification
  url: https://smartenergycodecompany.co.uk/documents/sec-subsidiary-documents/sec-appendix-ad-dcc-user-interface-specification-duis/
- group: docs
  title: ''
  type: Specification
  url: https://smartenergycodecompany.co.uk/documents/sec-subsidiary-documents/sec-appendix-ae-dcc-user-interface-code-of-connection/
- group: docs
  title: ''
  type: Schema
  url: https://www.smartdcc.co.uk/media/6490/duis-xml-schema-v51.docx
- group: other
  title: ''
  type: Dashboard
  url: https://www.smartdcc.co.uk/our-smart-network/network-data-dashboard/
- group: other
  title: ''
  type: Products
  url: https://www.smartdcc.co.uk/our-smart-network/network-products-services/dcc-boxed/
- group: other
  title: ''
  type: Regulation
  url: https://smartenergycodecompany.co.uk/the-smart-energy-code/
- group: build
  href: https://artifacts.apis.io/dcc-smart/packages/dcc-smart-packages.yml
  title: ''
  type: Packages
  url: packages/dcc-smart-packages.yml
- group: build
  href: https://artifacts.apis.io/dcc-smart/packages/dcc-smart-packages.yml
  title: ''
  type: SDKs
  url: packages/dcc-smart-packages.yml
- group: build
  href: https://artifacts.apis.io/dcc-smart/cli/dcc-smart-cli.yml
  title: ''
  type: CLI
  url: cli/dcc-smart-cli.yml
- group: design
  href: https://artifacts.apis.io/dcc-smart/components/dcc-smart-components.yml
  title: ''
  type: Components
  url: components/dcc-smart-components.yml
- group: start
  href: https://artifacts.apis.io/dcc-smart/sandbox/dcc-smart-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dcc-smart-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dcc-smart/conformance/dcc-smart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dcc-smart-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.smartdcc.co.uk/about-dcc/governance-regulations/governance-reports-policies/
- group: design
  href: https://artifacts.apis.io/dcc-smart/lifecycle/dcc-smart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dcc-smart-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.smartdcc.co.uk/our-smart-network/network-data-dashboard/performance/
- group: operate
  href: https://artifacts.apis.io/dcc-smart/changelog/dcc-smart-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dcc-smart-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/SmartDCCInnovation/dccboxed-signing-tool/releases
- group: operate
  title: ''
  type: Roadmap
  url: https://www.smartdcc.co.uk/our-smart-network/network-updates/
- group: auth
  href: https://artifacts.apis.io/dcc-smart/security/dcc-smart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dcc-smart-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.smartdcc.co.uk/media/sn5dn4hr/information-security-policy-3.pdf
- group: agent
  href: https://artifacts.apis.io/dcc-smart/well-known/dcc-smart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dcc-smart-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dcc-smart/llms/dcc-smart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dcc-smart-llms.txt
- group: design
  href: https://artifacts.apis.io/dcc-smart/vocabulary/dcc-smart-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dcc-smart-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/dcc-smart/json-schema/dcc-smart-dccboxed-keystore-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/dcc-smart-dccboxed-keystore-schema.json
- group: operate
  title: ''
  type: Support
  url: https://www.smartdcc.co.uk/contact-us-service-users/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartdcc.co.uk/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartdcc.co.uk/about-dcc/governance-regulations/charges/
- group: other
  href: https://artifacts.apis.io/dcc-smart/privacy/dcc-smart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dcc-smart-privacy-policy.yml
created: '2026-07-27'
description: Smart DCC (the Data Communications Company) is the Ofgem-licensed monopoly that operates Britain's national smart metering communications network, connecting electricity and gas smart meters in homes and businesses to energy suppliers, network operators and other authorised users over a single secure wide-area network. It sits in the middle of the United Kingdom energy value chain as shared infrastructure rather than as a retailer or a data marketplace, and it is regulated through the Smart Meter Communication Licence and governed by the Smart Energy Code. Its API posture reflects that position exactly. Britain mandated the infrastructure, not a consumer data right — there is no UK equivalent of the Australian Consumer Data Right for energy, so Smart DCC operates no consumer data-portability API and publishes no Green Button or Consumer Data Standards surface. The real production interface is the DCC User Interface Specification (DUIS), an XML web service reached over a DCC
  User Gateway Connection, plus the Self-Service Interface; the DUIS specification and its XML schema are published openly as Smart Energy Code subsidiary documents, but the gateway itself is closed to anyone who has not acceded to the Smart Energy Code and passed SMKI and User Entry Process Testing. The only self-serve, machine-readable contract Smart DCC publishes is an OpenAPI for the open-source DCC Boxed DUIS signing and validation tool on GitHub. Network statistics are shown on a public dashboard as a rendered web page with no documented open data API or bulk download, so both the consumer-data and market-data sides are effectively closed while the interface specification itself is open.
image: https://www.smartdcc.co.uk/assets/images/favicon.ico
json_schemas:
- name: Dcc Smart Dccboxed Keystore
  property_count: 0
  slug: dcc-smart-dccboxed-keystore
layout: provider
modified: '2026-07-27'
name: Smart DCC
nav: Providers
network: true
overview: 'Smart DCC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Sign API and Verify API. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  The Smart DCC catalog on APIs.io includes 1 Spectral governance ruleset.


  Smart DCC''s developer surface includes engineering blog, documentation, CLI, sandbox, changelog, support, pricing, and 36 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Smart DCC API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: dcc-smart-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.14
      facet: regulatory
      mean: 13.2
      score: 34.1
      weight: 0.15
    - against: base
      contribution: -1.98
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.28
  coverage:
    artifact_dirs: 33
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 47.3
    developer_ergonomics: 52.9
    discoverability: 64.3
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  open_source:
    applies: true
    score: 25.0
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: GB
      standard: smart-energy-code
    - jurisdiction: UK
      standard: uk-gdpr
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dcc-smart/dcc-smart-2026-08-07T164213.png
security:
- kind: authentication
  name: Smart DCC Authentication
  slug: dcc-smart-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Smart DCC Domain Security
  slug: dcc-smart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Smart DCC Vulnerability Disclosure
  slug: dcc-smart-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 2
skills:
- name: Sign a DUIS request with the DCC Boxed signing tool
  slug: dcc-smart-sign-duis-request
  url: https://artifacts.apis.io/dcc-smart/skills/dcc-smart-sign-duis-request.md
- name: Verify a DUIS response and strip its signature
  slug: dcc-smart-verify-duis-response
  url: https://artifacts.apis.io/dcc-smart/skills/dcc-smart-verify-duis-response.md
slug: dcc-smart
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Smart Metering
- Grid
- Metering Infrastructure
- Energy Data
website: https://www.smartdcc.co.uk/
---
