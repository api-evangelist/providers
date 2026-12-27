---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Amazon Transit Gateway Agentic Access
  operation_count: 5
  slug: amazon-transit-gateway-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Route Tables API from Amazon Transit Gateway — 1 operation(s) for route tables.
  name: Amazon Transit Gateway Route Tables API
  phrasing_intents:
  - id: CreateTransitGatewayRouteTable
    intent: Create a transit gateway route table
    question: How do I create a route table for a transit gateway?
  phrasing_ops: 1
  slug: amazon-transit-gateway-route-tables-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Transit Gateways API from Amazon Transit Gateway — 3 operation(s) for transit gateways.
  name: Amazon Transit Gateway Transit Gateways API
  phrasing_intents:
  - id: CreateTransitGateway
    intent: Create a transit gateway
    question: How do I create a transit gateway to connect my VPCs and on-premises networks?
  - id: DescribeTransitGateways
    intent: Describe transit gateways
    question: What transit gateways exist in my account?
  - id: DeleteTransitGateway
    intent: Delete a transit gateway
    question: How do I delete a transit gateway I no longer need?
  phrasing_ops: 3
  slug: amazon-transit-gateway-transit-gateways-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The VPC Attachments API from Amazon Transit Gateway — 1 operation(s) for vpc attachments.
  name: Amazon Transit Gateway VPC Attachments API
  phrasing_intents:
  - id: CreateTransitGatewayVpcAttachment
    intent: Attach a VPC to a transit gateway
    question: How do I connect a VPC to a transit gateway?
  phrasing_ops: 1
  slug: amazon-transit-gateway-vpc-attachments-api
artifact_total: 32
collections:
- collection_type: postman
  name: Amazon Transit Gateway Route Tables API
  slug: postman-amazon-transit-gateway-route-tables-api
- collection_type: postman
  name: Amazon Transit Gateway Route Tables Transit Gateways API
  slug: postman-amazon-transit-gateway-transit-gateways-api
- collection_type: postman
  name: Amazon Transit Gateway Route Tables VPC Attachments API
  slug: postman-amazon-transit-gateway-vpc-attachments-api
- collection_type: open
  name: Amazon Transit Gateway Route Tables API
  slug: open-amazon-transit-gateway-route-tables-api
- collection_type: open
  name: Amazon Transit Gateway Route Tables Transit Gateways API
  slug: open-amazon-transit-gateway-transit-gateways-api
- collection_type: open
  name: Amazon Transit Gateway Route Tables VPC Attachments API
  slug: open-amazon-transit-gateway-vpc-attachments-api
- collection_type: open
  name: Amazon Transit Gateway API
  slug: open-amazon-transit-gateway
common:
- group: design
  href: https://artifacts.apis.io/amazon-transit-gateway/rules/amazon-transit-gateway-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-transit-gateway-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-transit-gateway/rules/amazon-transit-gateway-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-transit-gateway-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-transit-gateway/rules/amazon-transit-gateway-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-transit-gateway-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-transit-gateway/vocabulary/amazon-transit-gateway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-transit-gateway-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-transit-gateway/data-model/amazon-transit-gateway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-transit-gateway-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-transit-gateway/cli/amazon-transit-gateway-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-transit-gateway-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-transit-gateway/conformance/amazon-transit-gateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-transit-gateway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-transit-gateway/llms/amazon-transit-gateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-transit-gateway-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-transit-gateway/well-known/amazon-transit-gateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-transit-gateway-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-transit-gateway/well-known/amazon-transit-gateway-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-transit-gateway-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-transit-gateway/well-known/amazon-transit-gateway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-transit-gateway-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-transit-gateway/hosts/amazon-transit-gateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-transit-gateway-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-transit-gateway/vendors/amazon-transit-gateway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-transit-gateway-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/vpc/latest/tgw/tgw-getting-started.html
- group: operate
  href: https://artifacts.apis.io/amazon-transit-gateway/rate-limits/amazon-transit-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-transit-gateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-transit-gateway/finops/amazon-transit-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-transit-gateway-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/transit-gateway/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-transit-gateway/plans/amazon-transit-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-transit-gateway-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-transit-gateway/capabilities/amazon-transit-gateway-capability-edges.yml
  title: Amazon Transit Gateway Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-transit-gateway-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-transit-gateway/overview
- group: agent
  href: https://artifacts.apis.io/amazon-transit-gateway/agentic-access/amazon-transit-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-transit-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transit-gateway/security/amazon-transit-gateway-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-transit-gateway-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transit-gateway/security/amazon-transit-gateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-transit-gateway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transit-gateway/security/amazon-transit-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-transit-gateway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transit-gateway/authentication/amazon-transit-gateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-transit-gateway-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/transit-gateway/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/vpc/latest/tgw/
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
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/networking-and-content-delivery/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/vpc/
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
- group: other
  title: ''
  type: Knowledge Center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-transit-gateway
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/amazon-transit-gateway/refs/heads/main/rules/amazon-transit-gateway-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/amazon-transit-gateway/refs/heads/main/vocabulary/amazon-transit-gateway-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-transit-gateway/terms/amazon-transit-gateway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-transit-gateway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-transit-gateway/privacy/amazon-transit-gateway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-transit-gateway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-transit-gateway/compliance/amazon-transit-gateway-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-transit-gateway-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-transit-gateway/eligibility/amazon-transit-gateway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-transit-gateway-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-transit-gateway/ai-preferences/amazon-transit-gateway-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-transit-gateway-ai-preferences.yml
created: '2024-01-15'
description: Amazon Transit Gateway connects VPCs and on-premises networks through a central hub, simplifying network architecture and reducing operational complexity for large-scale cloud deployments.
examples:
- key_count: 2
  name: Amazon Transit Gateway Example
  slug: amazon-transit-gateway-example
features:
- description: Automate operational tasks with Amazon Transit Gateway.
  name: Automation
- description: Programmatic access to Amazon Transit Gateway resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Transit Gateway Finops
  primary_unit: hour / vpc attachment
  service_category: ''
  slug: amazon-transit-gateway-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: Amazon Transit Gateway
  property_count: 8
  slug: amazon-transit-gateway
- name: Tag
  property_count: 2
  slug: amazon-transit-gateway-tag
- name: TransitGateway
  property_count: 6
  slug: amazon-transit-gateway-transit-gateway
json_structures:
- name: Amazon Transit Gateway Structure
  property_count: 0
  slug: amazon-transit-gateway-structure
- name: Amazon Transit Gateway Tag Structure
  property_count: 0
  slug: amazon-transit-gateway-tag-structure
- name: Amazon Transit Gateway Transit Gateway Structure
  property_count: 0
  slug: amazon-transit-gateway-transit-gateway-structure
jsonld:
- class_count: 7
  name: Amazon Transit Gateway Context
  property_count: 5
  slug: amazon-transit-gateway-context
layout: provider
modified: '2026-05-19'
name: Amazon Transit Gateway
nav: Providers
network: true
overview: 'Amazon Transit Gateway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Route Tables API, Transit Gateways API, and VPC Attachments API. Tagged areas include Amazon Web Services, Cloud Networking, Network Hub, Networking, and Transit Gateway.


  The Amazon Transit Gateway catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Transit Gateway''s developer surface includes CLI, getting-started guide, pricing, authentication, developer portal, documentation, support, and 45 more developer resources.'
plans:
- name: Amazon Transit Gateway Plans Pricing
  plan_count: 2
  slug: amazon-transit-gateway-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Amazon Transit Gateway Rate Limits
  slug: amazon-transit-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Transit Gateway — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-transit-gateway-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Transit Gateway API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: amazon-transit-gateway-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Amazon Transit Gateway API Rules
  rule_count: 14
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 10
  slug: amazon-transit-gateway-spectral-rules
score:
  band: exemplar
  composite: 70.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 67.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.11
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.4
    catalog_earned_first_party: 8.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 67.9
    developer_ergonomics: 80.2
    discoverability: 76.8
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 70.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/amazon-transit-gateway/amazon-transit-gateway-2026-06-20T171838.png
security:
- kind: authentication
  name: Amazon Transit Gateway Authentication
  slug: amazon-transit-gateway-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Transit Gateway Domain Security
  slug: amazon-transit-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Transit Gateway Vulnerability Disclosure
  slug: amazon-transit-gateway-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Transit Gateway Trust Center
  slug: amazon-transit-gateway-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-transit-gateway
tags:
- Amazon Web Services
- Cloud Networking
- Network Hub
- Networking
- Transit Gateway
- VPC
use_cases:
- description: Use Amazon Transit Gateway to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/transit-gateway/
---
