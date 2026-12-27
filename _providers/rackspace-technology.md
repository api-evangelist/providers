---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: Rackspace Technology Agentic Access
  operation_count: 77
  slug: rackspace-technology-agentic-access
  summary_line: 77 operations · 26 acting · 2 human-in-the-loop
api_count: 26
apis:
- description: The Rackspace Ticketing API (v2.0) lets customers and partners create, read, and manage support tickets programmatically.
  name: Rackspace Ticketing API
  slug: ticketing-api
- description: The Dedicated Load Balancer V3 (dlbv3) API provisions and manages dedicated load balancers for Rackspace customers. Internal BPI and F5 load-balancer RAML specifications are also included for referenc
  name: Rackspace Dedicated Load Balancer API
  slug: load-balancers-api
- description: The Rackspace Metrics API (2.0) ingests and queries time-series metric data for monitoring infrastructure and applications.
  name: Rackspace Metrics API
  slug: metrics-api
- description: The Rackspace Monitoring API (1.0) configures monitoring checks, alarms, and notification plans for cloud and dedicated infrastructure.
  name: Rackspace Monitoring API
  slug: monitoring-api
- description: The Rackspace Cloud Orchestration API (1.0) deploys multi-resource cloud stacks via templates.
  name: Rackspace Cloud Orchestration API
  slug: cloud-orchestration-api
- description: The Rackspace Cloud Feeds API (1.0) provides Atom-style event feeds for cloud product activity and notifications.
  name: Rackspace Cloud Feeds API
  slug: cloud-feeds-api
- description: The Rackspace Billing API (V2) returns invoices, transactions, and account billing data programmatically.
  name: Rackspace Billing API
  slug: billing-api
- baseURL: https://accounts.api.rackspacecloud.com
  baseurl_source: spec
  description: Customer contact operations.
  name: Rackspace Technology Contacts API
  slug: rackspace-technology-contacts-api
- baseURL: https://offerings.api.rackspacecloud.com
  baseurl_source: spec
  description: Currency lookup.
  name: Rackspace Technology Currency API
  slug: rackspace-technology-currency-api
- baseURL: https://dns.api.rackspacecloud.com/v1.0
  baseurl_source: spec
  description: DNS domain (zone) operations.
  name: Rackspace Technology Domains API
  slug: rackspace-technology-domains-api
- baseURL: https://dns.api.rackspacecloud.com/v1.0
  baseurl_source: spec
  description: Per-account usage limits and rate caps.
  name: Rackspace Technology Limits API
  slug: rackspace-technology-limits-api
- baseURL: https://accounts.api.rackspacecloud.com
  baseurl_source: spec
  description: Resource-level customer metadata.
  name: Rackspace Technology Metadata API
  slug: rackspace-technology-metadata-api
- baseURL: https://identity.api.rackspacecloud.com
  baseurl_source: spec
  description: Multi-factor authentication setup and operations.
  name: Rackspace Technology MultiFactor API
  slug: rackspace-technology-multifactor-api
- baseURL: https://offerings.api.rackspacecloud.com
  baseurl_source: spec
  description: Offering catalog operations.
  name: Rackspace Technology Offerings API
  slug: rackspace-technology-offerings-api
- baseURL: https://identity.api.rackspacecloud.com
  baseurl_source: spec
  description: Phone PIN operations for verbal account verification.
  name: Rackspace Technology PhonePin API
  slug: rackspace-technology-phonepin-api
- baseURL: https://offerings.api.rackspacecloud.com
  baseurl_source: spec
  description: Commit and volume pricing grid operations.
  name: Rackspace Technology Pricing API
  slug: rackspace-technology-pricing-api
- baseURL: https://offerings.api.rackspacecloud.com
  baseurl_source: spec
  description: Product catalog operations.
  name: Rackspace Technology Products API
  slug: rackspace-technology-products-api
- baseURL: https://dns.api.rackspacecloud.com/v1.0
  baseurl_source: spec
  description: DNS record operations within a domain.
  name: Rackspace Technology Records API
  slug: rackspace-technology-records-api
- baseURL: https://identity.api.rackspacecloud.com
  baseurl_source: spec
  description: Global and tenant role assignments.
  name: Rackspace Technology Roles API
  slug: rackspace-technology-roles-api
- baseURL: https://identity.api.rackspacecloud.com
  baseurl_source: spec
  description: Secret question and answer operations.
  name: Rackspace Technology SecretQA API
  slug: rackspace-technology-secretqa-api
- baseURL: https://identity.api.rackspacecloud.com
  baseurl_source: spec
  description: Tenant (account) operations.
  name: Rackspace Technology Tenants API
  slug: rackspace-technology-tenants-api
- baseURL: https://identity.api.rackspacecloud.com
  baseurl_source: spec
  description: Authentication and token validation operations.
  name: Rackspace Technology Tokens API
  slug: rackspace-technology-tokens-api
- baseURL: https://identity.api.rackspacecloud.com
  baseurl_source: spec
  description: User account operations.
  name: Rackspace Technology Users API
  slug: rackspace-technology-users-api
- baseURL: https://identity.api.rackspacecloud.com
  baseurl_source: spec
  conformant_ops: 2
  description: Service version metadata.
  name: Rackspace Technology Versions API
  slug: rackspace-technology-versions-api
- baseURL: https://accounts.api.rackspacecloud.com
  baseurl_source: spec
  description: Customer-account lookup and history operations.
  name: Rackspace Technology Customer Accounts API
  slug: rackspace-technology-customer-accounts-api
- baseURL: https://dns.api.rackspacecloud.com/v1.0
  baseurl_source: spec
  description: Reverse DNS (PTR) record operations.
  name: Rackspace Technology Reverse DNS API
  slug: rackspace-technology-reverse-dns-api
artifact_total: 93
collections:
- collection_type: open
  name: Rackspace Cloud DNS Contacts API
  slug: open-rackspace-technology-contacts-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Currency API
  slug: open-rackspace-technology-currency-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts CustomerAccounts API
  slug: open-rackspace-technology-customeraccounts-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Domains API
  slug: open-rackspace-technology-domains-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Limits API
  slug: open-rackspace-technology-limits-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Metadata API
  slug: open-rackspace-technology-metadata-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts MultiFactor API
  slug: open-rackspace-technology-multifactor-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Offerings API
  slug: open-rackspace-technology-offerings-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts PhonePin API
  slug: open-rackspace-technology-phonepin-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Pricing API
  slug: open-rackspace-technology-pricing-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Products API
  slug: open-rackspace-technology-products-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Records API
  slug: open-rackspace-technology-records-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts ReverseDNS API
  slug: open-rackspace-technology-reversedns-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Roles API
  slug: open-rackspace-technology-roles-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts SecretQA API
  slug: open-rackspace-technology-secretqa-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Tenants API
  slug: open-rackspace-technology-tenants-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Tokens API
  slug: open-rackspace-technology-tokens-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Users API
  slug: open-rackspace-technology-users-api
- collection_type: open
  name: Rackspace Cloud DNS Contacts Versions API
  slug: open-rackspace-technology-versions-api
common:
- group: commercial
  href: https://artifacts.apis.io/rackspace-technology/plans/rackspace-technology-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rackspace-technology-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rackspace-technology/rate-limits/rackspace-technology-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rackspace-technology-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rackspace-technology/finops/rackspace-technology-finops.yml
  title: ''
  type: FinOps
  url: finops/rackspace-technology-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rackerlabs/cloudfeeds-catalog/issues
- group: agent
  href: https://artifacts.apis.io/rackspace-technology/agentic-access/rackspace-technology-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rackspace-technology-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rackspace-technology/security/rackspace-technology-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rackspace-technology-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rackspace-technology/security/rackspace-technology-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rackspace-technology-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rackspace-technology/security/rackspace-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rackspace-technology-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rackspace-technology/authentication/rackspace-technology-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rackspace-technology-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rackspace-technology
- group: company
  title: ''
  type: Website
  url: https://www.rackspace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rackspace.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rackspace.com/reference/
- group: operate
  title: ''
  type: Support
  url: https://support.rackspace.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rackspace.com/blog/feed
- group: build
  title: Rackspace GitHub Org
  type: GitHubOrganization
  url: https://github.com/rackspace
- group: build
  title: RackerLabs GitHub Org
  type: GitHubOrganization
  url: https://github.com/rackerlabs
- group: build
  title: Go SDK (gophercloud, archived)
  type: SDKs
  url: https://github.com/rackspace/gophercloud
- group: build
  title: PHP SDK (php-opencloud)
  type: SDKs
  url: https://github.com/rackspace/php-opencloud
- group: build
  title: .NET SDK (openstack.net)
  type: SDKs
  url: https://github.com/rackspace/openstack.net
- group: build
  title: Java SDK (jclouds, archived)
  type: SDKs
  url: https://github.com/rackspace/jclouds
- group: build
  title: Ruby SDK (fog, archived)
  type: SDKs
  url: https://github.com/rackspace/fog
- group: build
  title: Rack CLI (unmaintained)
  type: CLI
  url: https://github.com/rackspace/rack
- group: build
  title: Repose API Middleware Platform
  type: Tools
  url: https://github.com/rackerlabs/repose
- group: build
  title: API Checker (WADL contract validator)
  type: Tools
  url: https://github.com/rackerlabs/api-checker
- group: build
  title: Mimic API Mock Service
  type: Tools
  url: https://github.com/rackerlabs/mimic
- group: build
  title: Atom Hopper (Java ATOMpub Server, powers Cloud Feeds)
  type: Tools
  url: https://github.com/rackerlabs/atom-hopper
- group: build
  title: Auter Auto-Update Tool
  type: Tools
  url: https://github.com/rackerlabs/auter
- group: build
  title: Scantron Distributed Scanner
  type: Tools
  url: https://github.com/rackerlabs/scantron
- group: build
  title: Configsnap Linux State Tool
  type: Tools
  url: https://github.com/rackerlabs/configsnap
- group: build
  title: Genestack Flex Cloud Platform
  type: Tools
  url: https://github.com/rackerlabs/genestack
- group: build
  title: Understack Bare-Metal Stack
  type: Tools
  url: https://github.com/rackerlabs/understack
- group: build
  title: Keystone RXT (Federated Keystone with Rackspace Global Auth)
  type: Tools
  url: https://github.com/rackerlabs/keystone-rxt
- group: build
  title: External-DNS Rackspace Cloud DNS Webhook
  type: Tools
  url: https://github.com/rackerlabs/external-dns-rackspace-webhook
- group: build
  title: cert-manager Webhook for Rackspace Cloud DNS
  type: Tools
  url: https://github.com/rackerlabs/cert-manager-webhook-rackspace
- group: build
  title: Terraform Provider for Rackspace Cloud DNS
  type: Tools
  url: https://github.com/rackerlabs/terraform-provider-raxclouddns
- group: build
  title: Terraform Provider for Rackspace Spot
  type: Tools
  url: https://github.com/rackerlabs/terraform-provider-spot
- group: build
  title: Rackspace Spot SDK
  type: Tools
  url: https://github.com/rackerlabs/spot-sdk
- group: design
  href: https://artifacts.apis.io/rackspace-technology/rules/rackspace-technology-rules.yml
  title: Rackspace Technology Spectral Ruleset
  type: SpectralRules
  url: rules/rackspace-technology-rules.yml
- group: design
  href: https://artifacts.apis.io/rackspace-technology/json-ld/rackspace-technology-context.jsonld
  title: Rackspace Technology JSON-LD Context
  type: JSONLD
  url: json-ld/rackspace-technology-context.jsonld
- group: design
  href: https://artifacts.apis.io/rackspace-technology/vocabulary/rackspace-technology-vocabulary.yml
  title: Rackspace Technology Vocabulary
  type: Vocabulary
  url: vocabulary/rackspace-technology-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.rackspace.com/marketplace
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.rackspace.com/llms.txt
created: '2026-05-04'
description: Rackspace Technology is a multicloud solutions provider offering managed services, professional services, and consulting across cloud infrastructure, applications, data, AI, and cybersecurity. The company operates as a trusted operator of the full stack from governed private cloud to AI in production, with offerings spanning private, public, and hybrid cloud, VMware, OpenStack, Kubernetes, Microsoft 365, ERP/CRM, and security services. Rackspace exposes a broad set of public APIs covering ticketing, DNS, load balancing, monitoring, metrics, cloud orchestration, billing, identity, and customer service.
examples:
- key_count: 2
  name: Rackspace Cloud Dns Create Domain Example
  slug: rackspace-cloud-dns-create-domain-example
- key_count: 2
  name: Rackspace Cloud Dns List Domains Example
  slug: rackspace-cloud-dns-list-domains-example
- key_count: 2
  name: Rackspace Cloud Identity Authenticate Example
  slug: rackspace-cloud-identity-authenticate-example
- key_count: 2
  name: Rackspace Customer Service List Accounts Example
  slug: rackspace-customer-service-list-accounts-example
- key_count: 2
  name: Rackspace Offer Get Offerings Example
  slug: rackspace-offer-get-offerings-example
finops:
- has_sources: false
  method: generated
  name: Rackspace Technology Finops
  primary_unit: ''
  service_category: API
  slug: rackspace-technology-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rackspace-technology.png
json_schemas:
- name: Domain
  property_count: 9
  slug: rackspace-cloud-dns-domain
- name: Record
  property_count: 9
  slug: rackspace-cloud-dns-record
- name: Token
  property_count: 3
  slug: rackspace-cloud-identity-token
- name: User
  property_count: 7
  slug: rackspace-cloud-identity-user
- name: CustomerAccount
  property_count: 7
  slug: rackspace-customer-service-customer-account
- name: Offering
  property_count: 8
  slug: rackspace-offer-offering
- name: CommitGridList
  property_count: 1
  slug: rackspace-technology-commit-grid-list
- name: CommitGrid
  property_count: 4
  slug: rackspace-technology-commit-grid
- name: ContactList
  property_count: 1
  slug: rackspace-technology-contact-list
- name: Contact
  property_count: 7
  slug: rackspace-technology-contact
- name: Currency
  property_count: 3
  slug: rackspace-technology-currency
- name: DiscountCalculationRequest
  property_count: 5
  slug: rackspace-technology-discount-calculation-request
- name: DiscountCalculationResponse
  property_count: 6
  slug: rackspace-technology-discount-calculation-response
- name: Limit
  property_count: 7
  slug: rackspace-technology-limit
- name: LimitTypes
  property_count: 1
  slug: rackspace-technology-limit-types
- name: Limits
  property_count: 2
  slug: rackspace-technology-limits
- name: MetadataDetails
  property_count: 7
  slug: rackspace-technology-metadata-details
- name: MetadataList
  property_count: 1
  slug: rackspace-technology-metadata-list
- name: Metadata
  property_count: 3
  slug: rackspace-technology-metadata
- name: MobilePhone
  property_count: 3
  slug: rackspace-technology-mobile-phone
- name: ProductList
  property_count: 2
  slug: rackspace-technology-product-list
- name: Product
  property_count: 10
  slug: rackspace-technology-product
- name: RoleList
  property_count: 1
  slug: rackspace-technology-role-list
- name: Role
  property_count: 5
  slug: rackspace-technology-role
- name: TenantList
  property_count: 1
  slug: rackspace-technology-tenant-list
- name: Tenant
  property_count: 4
  slug: rackspace-technology-tenant
- name: Version
  property_count: 4
  slug: rackspace-technology-version
- name: Versions
  property_count: 1
  slug: rackspace-technology-versions
- name: VolumeGridList
  property_count: 1
  slug: rackspace-technology-volume-grid-list
- name: VolumeGrid
  property_count: 4
  slug: rackspace-technology-volume-grid
json_structures:
- name: Rackspace Cloud Dns Domain Structure
  property_count: 0
  slug: rackspace-cloud-dns-domain-structure
- name: Rackspace Cloud Identity Token Structure
  property_count: 0
  slug: rackspace-cloud-identity-token-structure
jsonld:
- class_count: 42
  name: Rackspace Technology Context
  property_count: 9
  slug: rackspace-technology-context
layout: provider
modified: '2026-05-19'
name: Rackspace Technology
nav: Providers
network: true
overview: 'Rackspace Technology is listed with 26 APIs on the [APIs.io](https://apis.io/) network, including Contacts API, Currency API, Domains API, and 23 more. Tagged areas include Cloud, Managed Service, Multi-Cloud, Infrastructure, and DevOps.


  The Rackspace Technology catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rackspace Technology''s developer surface includes authentication, documentation, API reference, support, engineering blog, CLI, tooling, and 36 more developer resources.'
plans:
- name: Rackspace Technology Plans Pricing
  plan_count: 1
  slug: rackspace-technology-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Rackspace Technology Rate Limits
  slug: rackspace-technology-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rackspace Technology — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rackspace-technology-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Rackspace Technology API Rules
  rule_count: 34
  severity_counts:
    error: 16
    hint: 2
    info: 0
    warn: 16
  slug: rackspace-technology-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 35.4
    developer_ergonomics: 60.5
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 60.9
      derived: 23
      marker_coverage: 100.0
      total: 23
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rackspace-technology/rackspace-technology-2026-06-20T192513.png
security:
- kind: authentication
  name: Rackspace Technology Authentication
  slug: rackspace-technology-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rackspace Technology Domain Security
  slug: rackspace-technology-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rackspace Technology Vulnerability Disclosure
  slug: rackspace-technology-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rackspace Technology Trust Center
  slug: rackspace-technology-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: rackspace-technology
tags:
- Cloud
- Managed Service
- Multi-Cloud
- Infrastructure
- DevOps
website: https://www.rackspace.com/
---
