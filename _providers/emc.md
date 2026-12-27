---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.delltechnologies.com/en-us/index.htm'', ''status'': 301, ''note'': ''declared website redirects to https://www.dell.com/en-us — a different registrable domain (delltechnologies.com -> dell.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 2
apis:
- description: The ECS Management REST API provides programmatic access to manage Dell EMC Elastic Cloud Storage (ECS) object storage platform. It supports namespace management, user management, storage pool configu
  name: EMC ECS Management REST API
  slug: ecs-management-api
- description: The Unisphere Management REST API provides programmatic access to manage Dell EMC Unity and PowerStore storage arrays. It supports storage resource provisioning, performance monitoring, alert manageme
  name: EMC Unisphere REST API
  slug: unisphere-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/emc/hosts/emc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emc-hosts.yml
- group: other
  href: https://artifacts.apis.io/emc/vendors/emc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emc-vendors.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/dell/PyU4V/blob/master/LICENSE
- group: other
  title: Dell Technologies
  type: ParentCompany
  url: https://apis.io/providers/dell-technologies/
- group: auth
  href: https://artifacts.apis.io/emc/security/emc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emc/security/emc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emc-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emccorp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emc-corporation
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dell.com/apis
- group: operate
  title: ''
  type: Support
  url: https://www.dell.com/support/home/en-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dell.com/
- group: build
  href: https://artifacts.apis.io/emc/packages/emc-packages.yml
  title: ''
  type: Packages
  url: packages/emc-packages.yml
- group: build
  href: https://artifacts.apis.io/emc/packages/emc-packages.yml
  title: ''
  type: SDKs
  url: packages/emc-packages.yml
- group: agent
  href: https://artifacts.apis.io/emc/well-known/emc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emc-well-known.yml
- group: auth
  href: https://artifacts.apis.io/emc/security/emc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/emc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emc/security/emc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/emc/conformance/emc-conformance.yml
  title: ''
  type: Compliance
  url: conformance/emc-conformance.yml
- group: design
  href: https://artifacts.apis.io/emc/conformance/emc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emc-conformance.yml
- group: design
  href: https://artifacts.apis.io/emc/errors/emc-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/emc-error-codes.yml
- group: auth
  href: https://artifacts.apis.io/emc/authentication/emc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emc-authentication.yml
- group: design
  href: https://artifacts.apis.io/emc/conventions/emc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emc-conventions.yml
- group: design
  href: https://artifacts.apis.io/emc/data-model/emc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emc-data-model.yml
- group: design
  href: https://artifacts.apis.io/emc/lifecycle/emc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emc-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/emc/changelog/emc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emc-changelog.yml
- group: agent
  href: https://artifacts.apis.io/emc/mcp/emc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/emc-mcp.yml
- group: start
  href: https://artifacts.apis.io/emc/sandbox/emc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/emc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/emc/vocabulary/emc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emc-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/emc/rate-limits/emc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emc/plans/emc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emc-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/emc/finops/emc-finops.yml
  title: ''
  type: FinOps
  url: finops/emc-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dell.com/apis
- group: company
  title: ''
  type: Blog
  url: https://www.dell.com/en-us/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dell.com/en-us/lp/terms-of-sale
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dell.com/en-us/lp/legal/privacy-statement
- group: start
  title: ''
  type: SignUp
  url: https://www.dell.com/en-us/lp/sign-in
- group: company
  title: ''
  type: Website
  url: https://www.delltechnologies.com/en-us/index.htm
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/EMCECS
- group: other
  href: https://artifacts.apis.io/emc/compliance/emc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/emc-compliance.yml
created: '2026-03-24'
description: 'EMC Corporation, acquired by Dell Technologies in 2016 and now operating as Dell EMC, builds enterprise storage, data management and data protection platforms — ECS/ObjectScale object storage, Unity, VNX, PowerMax (VMAX lineage), PowerScale (Isilon) and PowerFlex (ScaleIO). Two management APIs are profiled: the ECS Management REST API and the Unisphere REST API. Both are appliance APIs served on port 4443 and 8443 by hardware the customer owns, so there is no EMC-operated endpoint, no API key, no plan and no rate limit — a fact that shapes every artifact in this repo. ECS is multi-protocol, implementing the Amazon S3, OpenStack Swift, EMC Atmos, EMC CAS, HDFS and NFSv3 interfaces, which means an S3-speaking application integrates by changing an endpoint rather than writing a connector. No OpenAPI is publicly downloadable: Dell publishes references on developer.dell.com, but the portal is a client-rendered SPA whose specification API returns HTTP 401 to anonymous callers, so
  this profile is built from EMC''s own published client libraries on github.com/EMCECS and github.com/dell.'
features:
- Enterprise-grade object and block storage
- Multi-protocol support (S3, Swift, Atmos, HDFS)
- Geo-distributed replication
- Namespace and tenant management
- Role-based access control
- Performance monitoring and alerting
- Storage pool and provisioning management
finops:
- has_sources: false
  method: generated
  name: EMC Finops
  primary_unit: request
  service_category: API
  slug: emc-finops
  template: true
image: /assets/icons/emc.png
integrations:
- VMware vSphere
- Microsoft Hyper-V
- Amazon S3
- OpenStack Swift
- Hadoop HDFS
- Kubernetes CSI
- Ansible
layout: provider
modified: '2026-08-29'
name: EMC
nav: Providers
network: true
overview: 'EMC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Infrastructure, Data Management, Data Protection, Enterprise Storage, and Object Storage.


  EMC''s developer surface includes documentation, support, authentication, changelog, sandbox, API reference, engineering blog, and 31 more developer resources.'
plans:
- name: EMC Plans Pricing
  plan_count: 0
  slug: emc-plans-pricing
press:
- date: ''
  title: Dell EMC Accelerates Artificial Intelligence Adoption for ...
  url: https://www.prnewswire.com/news-releases/dell-emc-accelerates-artificial-intelligence-adoption-for-digital-transformation-300693271.html
- date: ''
  title: EMC Insurance Adopts Full Suite of CLARA Analytics AI- ...
  url: https://claraanalytics.com/news/emc-insurance-adopts-full-suite-of-clara-analytics-ai-based-products/
- date: ''
  title: Dell Technologies Makes Artificial Intelligence and Machine ...
  url: https://www.dell.com/en-us/dt/corporate/newsroom/announcements/detailpage.press-releases~usa~2018~05~dell-technologies-makes-artificial-intelligence-and-machine-learning-real.htm
- date: ''
  title: 'Modeling for EMC: From Physics to AI'
  url: https://www.emcs.org/event/modeling-for-emc-from-physics-to-ai/
- date: ''
  title: Comparative Study of AI Methods for EMC Prediction in ...
  url: https://www.mdpi.com/2079-9292/15/1/165
random_paper: 29
rate_limits:
- limit_count: 0
  name: EMC Rate Limits
  slug: emc-rate-limits
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 29.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.69
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 31.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emc/emc-2026-06-20T180631.png
security:
- kind: authentication
  name: EMC Authentication
  slug: emc-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EMC Domain Security
  slug: emc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EMC Vulnerability Disclosure
  slug: emc-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: EMC Trust Center
  slug: emc-trust-center
  summary_line: ISO 27001, SOC 1 Type 2, SOC 2 Type 2, PCI DSS (Level 2 Merchant), Common Criteria (EAL2+, ALC_FLR.2), O-TTPS / ISO-IEC 20243:2023, TISAX, IRAP, Cyber Essentials, Esquema Nacional de Seguridad (ENS), NHS DSPT, Swift CSP, JOSCAR, CyberGRX, CyberVadis, KY3P, EU Data Act
slug: emc
tags:
- Cloud Infrastructure
- Data Management
- Data Protection
- Enterprise Storage
- Object Storage
- Storage
- S3 Compatible
- Fortune 500
use_cases:
- Managing enterprise storage infrastructure programmatically
- Automating storage provisioning for cloud workloads
- Monitoring storage array health and performance
- Configuring data protection and replication policies
- Managing multi-tenant storage environments
website: https://www.delltechnologies.com/en-us/index.htm
---
