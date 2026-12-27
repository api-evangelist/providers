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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/aktoria-robotics/security/aktoria-robotics-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aktoria-robotics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aktoria-robotics/authentication/aktoria-robotics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aktoria-robotics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aktoria-robotics/well-known/aktoria-robotics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aktoria-robotics-security.txt
- group: agent
  href: https://artifacts.apis.io/aktoria-robotics/well-known/aktoria-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aktoria-robotics-well-known.yml
- group: other
  href: https://artifacts.apis.io/aktoria-robotics/hosts/aktoria-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aktoria-robotics-hosts.yml
- group: build
  href: https://artifacts.apis.io/aktoria-robotics/integrations/aktoria-robotics-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aktoria-robotics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aktoria-robotics/vendors/aktoria-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aktoria-robotics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aktoria.com/terms.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.aktoria.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aktoria.com/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aktoria.com/
- group: auth
  href: https://artifacts.apis.io/aktoria-robotics/security/aktoria-robotics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aktoria-robotics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aktoria-robotics/security/aktoria-robotics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aktoria-robotics-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://aktoria.com/
- group: operate
  title: ''
  type: Contact
  url: mailto:founders@aktoria.com
- group: auth
  href: https://artifacts.apis.io/aktoria-robotics/security/aktoria-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aktoria-robotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aktoria-robotics/llms/aktoria-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aktoria-robotics-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aktoria-robotics
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aktoria.com/privacy.html
coverage:
  checked: '2026-12-08'
  detail: Docs provide only an empty OpenAPI placeholder with no operations.
  evidence:
  - status: 200
    url: https://docs.aktoria.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Aktoria Robotics is a San Francisco-based robotics company (Y Combinator Summer 2026 batch) building a teleoperation and remote-operation layer for robots under the banner "Human as API for Robots." Its platform lets operators run any robot anywhere in the world, remotely collecting operational data from robot fleets 24 hours a day, monitoring and intervening in deployed fleets, and moving hardware through a train-to-deploy-to-monitor lifecycle. Founded in 2026 by Shreenabh Agrawal (robotics, Carnegie Mellon University) and Jaskaran Singh Walia (previously a researcher at Microsoft, MIT, CMU, Cambridge, and NUS), the company is at the pre-product-launch stage and does not yet publish a public developer API, SDKs, or documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aktoria-robotics.png
layout: provider
modified: '2026-07-17'
name: Aktoria Robotics
nav: Providers
network: true
overview: 'Aktoria Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Teleoperation, Robot Fleet Management, and Data Collection.


  Aktoria Robotics'' developer surface includes authentication, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 21.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.4
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aktoria-robotics/aktoria-robotics-2026-07-25T195523.png
security:
- kind: authentication
  name: Aktoria Robotics Authentication
  slug: aktoria-robotics-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aktoria Robotics Domain Security
  slug: aktoria-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Aktoria Robotics Vulnerability Disclosure
  slug: aktoria-robotics-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Aktoria Robotics Trust Center
  slug: aktoria-robotics-trust-center
  summary_line: trust center published
slug: aktoria-robotics
tags:
- Company
- Robotics
- Teleoperation
- Robot Fleet Management
- Data Collection
- Remote Operation
- Y Combinator
- Artificial Intelligence
website: https://aktoria.com/
---
