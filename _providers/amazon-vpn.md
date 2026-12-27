---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Amazon VPN Agentic Access
  operation_count: 1
  slug: amazon-vpn-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: The AWS VPN API (part of the Amazon EC2 API) provides programmatic access to create and manage VPN connections, customer gateways, virtual private gateways, and Client VPN endpoints. It enables config
  name: AWS VPN API
  slug: aws-vpn-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The AWS VPN API (Amazon EC2 Query API Subset) API from Amazon VPN — 1 operation(s) for aws vpn api (amazon ec2 query api subset).
  name: Amazon VPN AWS VPN API (Amazon EC2 Query API Subset) API
  phrasing_intents:
  - id: invokeVpnAction
    intent: Run a Site-to-Site or Client VPN action
    question: How do I call an AWS VPN operation through the EC2 Query API?
  phrasing_ops: 1
  slug: amazon-vpn-aws-vpn-api-amazon-ec2-query-api-subset-api
artifact_total: 25
asyncapis:
- description: ''
  name: Amazon Vpn Events
  slug: amazon-vpn-events
collections:
- collection_type: open
  name: AWS VPN API (Amazon EC2 Query API subset) AWS VPN API (Amazon EC2 Query API Subset) AWS VPN API (Amazon EC2 Query API Subset) AWS VPN API (Amazon EC2 Query API Subset) API
  slug: open-amazon-vpn-aws-vpn-api-amazon-ec2-query-api-subset-api
- collection_type: open
  name: AWS VPN API (Amazon EC2 Query API subset)
  slug: open-amazon-vpn
common:
- group: operate
  title: ''
  type: Deprecation
  url: https://aws.amazon.com/legal/service-terms/
- group: design
  href: https://artifacts.apis.io/amazon-vpn/rules/amazon-vpn-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-vpn-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpn/rules/amazon-vpn-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-vpn-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpn/json-ld/amazon-vpn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-vpn-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-vpn/vocabulary/amazon-vpn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-vpn-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpn/hosts/amazon-vpn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-vpn-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpn/vendors/amazon-vpn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-vpn-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-vpn/overview
- group: other
  href: https://artifacts.apis.io/amazon-vpn/capabilities/amazon-vpn-capability-edges.yml
  title: Amazon VPN Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-vpn-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-vpn/agentic-access/amazon-vpn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-vpn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpn/security/amazon-vpn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-vpn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpn/security/amazon-vpn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-vpn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpn/security/amazon-vpn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-vpn-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpn/authentication/amazon-vpn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-vpn-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/vpn/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/vpn/latest/s2svpn/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/vpc/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: build
  href: https://artifacts.apis.io/amazon-vpn/packages/amazon-vpn-packages.yml
  title: AWS SDK and CLI packages carrying the VPN operations
  type: Packages
  url: packages/amazon-vpn-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-vpn/packages/amazon-vpn-packages.yml
  title: First-party AWS SDKs (EC2 clients) for AWS VPN
  type: SDKs
  url: packages/amazon-vpn-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-vpn/well-known/amazon-vpn-well-known.yml
  title: .well-known probe index (security.txt served at aws.amazon.com)
  type: WellKnown
  url: well-known/amazon-vpn-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpn/well-known/amazon-vpn-security.txt
  title: AWS security.txt (RFC 9116)
  type: SecurityTxt
  url: well-known/amazon-vpn-security.txt
- group: auth
  title: AWS Vulnerability Disclosure Program
  type: Security
  url: https://vdp.aws.security/
- group: auth
  title: AWS compliance programs and certifications
  type: Compliance
  url: https://aws.amazon.com/compliance/programs/
- group: agent
  href: https://artifacts.apis.io/amazon-vpn/mcp/amazon-vpn-mcp.yml
  title: AWS MCP servers reaching the VPN surface
  type: MCPServer
  url: mcp/amazon-vpn-mcp.yml
- group: build
  href: https://artifacts.apis.io/amazon-vpn/mcp/amazon-vpn-tool-crosswalk.yml
  title: MCP tool to EC2 VPN action crosswalk
  type: ToolCrosswalk
  url: mcp/amazon-vpn-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-vpn/llms/amazon-vpn-llms.txt
  title: AWS Site-to-Site VPN llms.txt (published by AWS)
  type: LLMsTxt
  url: llms/amazon-vpn-llms.txt
- group: other
  href: https://artifacts.apis.io/amazon-vpn/overlays/amazon-vpn-aws-vpn-api-overlay.yaml
  title: API Evangelist Overlay for the AWS VPN API
  type: Overlay
  url: overlays/amazon-vpn-aws-vpn-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-vpn/conformance/amazon-vpn-conformance.yml
  title: Standards conformance (API layer and IPsec/IKE/BGP domain layer)
  type: Conformance
  url: conformance/amazon-vpn-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpn/errors/amazon-vpn-problem-types.yml
  title: Amazon EC2 Query API error catalog for the VPN actions
  type: ErrorCatalog
  url: errors/amazon-vpn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpn/lifecycle/amazon-vpn-lifecycle.yml
  title: Versioning, maintenance and retired-surface record
  type: Lifecycle
  url: lifecycle/amazon-vpn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpn/conventions/amazon-vpn-conventions.yml
  title: Cross-cutting API conventions, dry-run and reversibility
  type: Conventions
  url: conventions/amazon-vpn-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpn/conventions/amazon-vpn-conventions.yml
  title: Idempotency contract (CreateVpnConnection by default, ClientToken on four Client VPN actions)
  type: Idempotency
  url: conventions/amazon-vpn-conventions.yml
- group: operate
  href: https://artifacts.apis.io/amazon-vpn/changelog/amazon-vpn-changelog.yml
  title: AWS Site-to-Site VPN document history
  type: ChangeLog
  url: changelog/amazon-vpn-changelog.yml
- group: build
  href: https://artifacts.apis.io/amazon-vpn/cli/amazon-vpn-cli.yml
  title: AWS CLI command surface for AWS VPN (aws ec2)
  type: CLI
  url: cli/amazon-vpn-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpn/data-model/amazon-vpn-data-model.yml
  title: AWS VPN entity relationship graph
  type: DataModel
  url: data-model/amazon-vpn-data-model.yml
- group: agent
  href: https://artifacts.apis.io/amazon-vpn/skills/_index.yml
  title: Agent Skills for AWS VPN flows
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpn/asyncapi/amazon-vpn-events.yml
  title: AWS VPN event surface (AWS Health Dashboard / EventBridge)
  type: EventCatalog
  url: asyncapi/amazon-vpn-events.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-vpn/plans/amazon-vpn-plans-pricing.yml
  title: Published AWS VPN pricing
  type: Plans
  url: plans/amazon-vpn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-vpn/rate-limits/amazon-vpn-rate-limits.yml
  title: Amazon EC2 Query API throttling for the VPN actions
  type: RateLimits
  url: rate-limits/amazon-vpn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-vpn/finops/amazon-vpn-finops.yml
  title: FinOps framework mapping
  type: FinOps
  url: finops/amazon-vpn-finops.yml
- group: build
  href: https://artifacts.apis.io/amazon-vpn/examples/amazon-vpn-example.json
  title: AWS VPN request/response example
  type: Examples
  url: examples/amazon-vpn-example.json
- group: design
  href: https://artifacts.apis.io/amazon-vpn/json-ld/amazon-vpn-context.jsonld
  title: JSON-LD context
  type: JSONLDContext
  url: json-ld/amazon-vpn-context.jsonld
- group: docs
  title: Amazon EC2 API Reference - Actions
  type: APIReference
  url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_Operations.html
- group: start
  title: Get started with Site-to-Site VPN
  type: GettingStarted
  url: https://docs.aws.amazon.com/vpn/latest/s2svpn/SetUpVPNConnections.html
- group: commercial
  title: AWS VPN pricing
  type: Pricing
  url: https://aws.amazon.com/vpn/pricing/
- group: company
  title: AWS Networking & Content Delivery Blog
  type: Blog
  url: https://aws.amazon.com/blogs/networking-and-content-delivery/
- group: commercial
  href: https://artifacts.apis.io/amazon-vpn/terms/amazon-vpn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-vpn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpn/compliance/amazon-vpn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-vpn-compliance.yml
created: '2026-03-16'
description: 'AWS VPN solutions establish secure connections between on-premises networks, remote offices, client devices, and the AWS global network. AWS offers two types of private connectivity: AWS Site-to-Site VPN and AWS Client VPN, enabling encrypted tunnels between your network and Amazon Virtual Private Cloud.'
examples:
- key_count: 2
  name: Amazon VPN Example
  slug: amazon-vpn-example
features:
- description: Automate operational tasks with Amazon VPN.
  name: Automation
- description: Programmatic access to Amazon VPN resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon VPN Finops
  primary_unit: connection-hour
  service_category: ''
  slug: amazon-vpn-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-vpn.png
jsonld:
- class_count: 0
  name: Amazon Vpn Context
  property_count: 0
  slug: amazon-vpn-context
layout: provider
mcp_servers:
- description: Remote MCP server at knowledge-mcp.global.api.aws; 5 tools listed.
  name: AWS MCP servers reaching the VPN surface
  slug: aws-mcp-servers-reaching-the-vpn-surface
modified: '2026-09-01'
name: Amazon VPN
nav: Providers
network: true
overview: 'Amazon VPN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including AWS VPN API (Amazon EC2 Query API Subset) API, and 1 more. Tagged areas include Amazon Web Services, Networking, Security, VPN, and IPsec.


  The Amazon VPN catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Amazon VPN''s developer surface includes authentication, developer portal, documentation, developer console, support, signup flow, changelog, and 51 more developer resources.'
plans:
- name: Amazon VPN Plans Pricing
  plan_count: 5
  slug: amazon-vpn-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 7
  name: Amazon VPN Rate Limits
  slug: amazon-vpn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Amazon VPN API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: amazon-vpn-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Amazon VPN API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 7
  slug: amazon-vpn-spectral-rules
score:
  band: exemplar
  composite: 74.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.63
  coverage:
    artifact_dirs: 41
    catalog_earned: 78.0
    catalog_earned_first_party: 24.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 45.5
    contract_quality: 67.2
    developer_ergonomics: 82.0
    discoverability: 76.7
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 74.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-vpn/amazon-vpn-2026-06-20T171844.png
security:
- kind: authentication
  name: Amazon VPN Authentication
  slug: amazon-vpn-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon VPN Domain Security
  slug: amazon-vpn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon VPN Vulnerability Disclosure
  slug: amazon-vpn-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon VPN Trust Center
  slug: amazon-vpn-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 4
skills:
- name: audit-aws-vpn-inventory-in-a-region
  slug: amazon-vpn-audit-vpn-inventory
  url: https://artifacts.apis.io/amazon-vpn/skills/amazon-vpn-audit-vpn-inventory.md
- name: create-and-authorize-an-aws-client-vpn-endpoint
  slug: amazon-vpn-create-client-vpn-endpoint
  url: https://artifacts.apis.io/amazon-vpn/skills/amazon-vpn-create-client-vpn-endpoint.md
- name: create-an-aws-site-to-site-vpn-connection
  slug: amazon-vpn-create-site-to-site-vpn
  url: https://artifacts.apis.io/amazon-vpn/skills/amazon-vpn-create-site-to-site-vpn.md
- name: change-aws-site-to-site-vpn-tunnel-options-safely
  slug: amazon-vpn-rotate-tunnel-options
  url: https://artifacts.apis.io/amazon-vpn/skills/amazon-vpn-rotate-tunnel-options.md
slug: amazon-vpn
tags:
- Amazon Web Services
- Networking
- Security
- VPN
- IPsec
- Hybrid Cloud
- Connectivity
- Infrastructure
use_cases:
- description: Use Amazon VPN to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/vpn/
---
