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
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: agent
  href: https://artifacts.apis.io/elemental/llms/elemental-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elemental-llms.txt
- group: auth
  href: https://artifacts.apis.io/elemental/well-known/elemental-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elemental-security.txt
- group: agent
  href: https://artifacts.apis.io/elemental/well-known/elemental-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elemental-well-known.yml
- group: other
  href: https://artifacts.apis.io/elemental/hosts/elemental-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elemental-hosts.yml
- group: other
  href: https://artifacts.apis.io/elemental/vendors/elemental-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elemental-vendors.yml
- group: build
  href: https://artifacts.apis.io/elemental/packages/elemental-packages.yml
  title: ''
  type: SDKs
  url: packages/elemental-packages.yml
- group: build
  href: https://artifacts.apis.io/elemental/packages/elemental-packages.yml
  title: ''
  type: Packages
  url: packages/elemental-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: auth
  href: https://artifacts.apis.io/elemental/security/elemental-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elemental-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elemental/security/elemental-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elemental-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elemental/security/elemental-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elemental-domain-security.yml
- group: company
  title: AWS Elemental (elemental.com redirects here)
  type: Website
  url: https://aws.amazon.com/media-services/elemental
- group: docs
  title: AWS Elemental Appliances and Software User Guide
  type: Documentation
  url: https://docs.aws.amazon.com/elemental-appliances-software/latest/ug/
- group: docs
  title: Elemental Live REST API and User Guide
  type: APIReference
  url: https://d1.awsstatic.com/awselemental/api-userguide/Live_API-User-Guide.pdf
- group: company
  title: AWS Media & Entertainment Blog
  type: Blog
  url: https://aws.amazon.com/blogs/media/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/
coverage:
  checked: '2026-11-11'
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://d1.awsstatic.com/awselemental/api-userguide/Live_API-User-Guide.pdf
  - status: 404
    url: https://docs.aws.amazon.com/elemental-live/latest/apiref/
  - status: 403
    url: https://api.amazon.com/mcp
  - status: 403
    url: https://docs.aws.amazon.com/mcp
  - status: 403
    url: https://d1.awsstatic.com/mcp
  - status: 200
    url: https://aws.amazon.com/media-services/elemental
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Elemental (Elemental Technologies) was a Portland, Oregon video encoding and multiscreen delivery company founded in 2006 and backed by General Catalyst. Its software powered large over-the-top and broadcast video providers before Amazon Web Services acquired the company in 2015. The business now operates as the AWS Elemental brand within AWS Media Services, spanning cloud services (MediaConvert, MediaLive, MediaPackage, MediaConnect, MediaStore, MediaTailor) and on-premises appliances and software (Elemental Live, Elemental Server, Elemental Conductor, Elemental Statmux, Elemental Link). Elemental no longer operates an independent developer portal; its API surface is delivered through AWS SDKs and the AWS Elemental documentation. This profile was surfaced as a General Catalyst portfolio company; the investment exited via acquisition.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elemental.png
layout: provider
modified: '2026-11-11'
name: Elemental
nav: Providers
network: true
overview: 'Elemental is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Video Encoding, Media Services, and Streaming.


  Elemental''s developer surface includes support, signup flow, sandbox, getting-started guide, documentation, API reference, engineering blog, and 19 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 28.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 30.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elemental/elemental-2026-07-25T213123.png
security:
- kind: domain-security
  name: Elemental Domain Security
  slug: elemental-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Elemental Vulnerability Disclosure
  slug: elemental-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Elemental Trust Center
  slug: elemental-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: elemental
tags:
- Company
- Video
- Video Encoding
- Media Services
- Streaming
- Transcoding
- Broadcast
- Amazon Web Services
- Acquired
- Media
- Cloud
website: https://aws.amazon.com/media-services/elemental
---
