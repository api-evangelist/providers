---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 149
  human_in_the_loop: 17
  name: HashiCorp Agentic Access
  operation_count: 264
  slug: hashicorp-agentic-access
  summary_line: 264 operations · 149 acting · 17 human-in-the-loop
api_count: 1
apis:
- description: Terraform is an infrastructure as code tool that lets you build, change, and version infrastructure safely and efficiently.
  name: HashiCorp Terraform
  slug: hashicorp-terraform
- description: A simple and flexible scheduler and orchestrator to deploy and manage containers and non-containerized applications across on-prem and clouds.
  name: HashiCorp Nomad
  slug: hashicorp-nomad
- description: Consul is a service networking solution that enables teams to manage secure network connectivity between services and across multi-cloud environments.
  name: HashiCorp Consul
  slug: hashicorp-consul
- description: Securely access any system from anywhere based on user identity.
  name: HashiCorp Boundary
  slug: hashicorp-boundary
- description: Vagrant is the command line utility for managing the lifecycle of virtual machines for isolated, consistent development environments.
  name: HashiCorp Vagrant
  slug: hashicorp-vagrant
- description: The Auth API from HashiCorp — 17 operation(s) for auth.
  name: HashiCorp Auth API
  slug: hashicorp-auth-api
- description: The Identity API from HashiCorp — 49 operation(s) for identity.
  name: HashiCorp Identity API
  slug: hashicorp-identity-api
- description: The Secrets API from HashiCorp — 7 operation(s) for secrets.
  name: HashiCorp Secrets API
  slug: hashicorp-secrets-api
- description: The System API from HashiCorp — 107 operation(s) for system.
  name: HashiCorp System API
  slug: hashicorp-system-api
artifact_total: 22
collections:
- collection_type: open
  name: HashiCorp Vault Auth API
  slug: open-hashicorp-auth-api
- collection_type: open
  name: HashiCorp Vault Auth Identity API
  slug: open-hashicorp-identity-api
- collection_type: open
  name: HashiCorp Vault Auth Secrets API
  slug: open-hashicorp-secrets-api
- collection_type: open
  name: HashiCorp Vault Auth System API
  slug: open-hashicorp-system-api
- collection_type: open
  name: HashiCorp Vault API
  slug: open-hashicorp-vault
common:
- group: design
  href: https://artifacts.apis.io/hashicorp/rules/hashicorp-rules.yml
  title: ''
  type: Spectral
  url: rules/hashicorp-rules.yml
- group: design
  href: https://artifacts.apis.io/hashicorp/vocabulary/hashicorp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hashicorp-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/hashicorp/cli/hashicorp-cli.yml
  title: ''
  type: CLI
  url: cli/hashicorp-cli.yml
- group: operate
  href: https://artifacts.apis.io/hashicorp/changelog/hashicorp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hashicorp-changelog.yml
- group: design
  href: https://artifacts.apis.io/hashicorp/conventions/hashicorp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hashicorp-conventions.yml
- group: design
  href: https://artifacts.apis.io/hashicorp/errors/hashicorp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hashicorp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hashicorp/conformance/hashicorp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hashicorp-conformance.yml
- group: build
  href: https://artifacts.apis.io/hashicorp/mcp/hashicorp-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hashicorp-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hashicorp/mcp/hashicorp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hashicorp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hashicorp/well-known/hashicorp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hashicorp-well-known.yml
- group: other
  href: https://artifacts.apis.io/hashicorp/hosts/hashicorp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hashicorp-hosts.yml
- group: build
  href: https://artifacts.apis.io/hashicorp/integrations/hashicorp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hashicorp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hashicorp/vendors/hashicorp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hashicorp-vendors.yml
- group: build
  href: https://artifacts.apis.io/hashicorp/packages/hashicorp-packages.yml
  title: ''
  type: SDKs
  url: packages/hashicorp-packages.yml
- group: build
  href: https://artifacts.apis.io/hashicorp/packages/hashicorp-packages.yml
  title: ''
  type: Packages
  url: packages/hashicorp-packages.yml
- group: commercial
  href: https://artifacts.apis.io/hashicorp/plans/hashicorp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hashicorp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hashicorp/rate-limits/hashicorp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hashicorp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hashicorp/finops/hashicorp-finops.yml
  title: ''
  type: FinOps
  url: finops/hashicorp-finops.yml
- group: other
  href: https://artifacts.apis.io/hashicorp/capabilities/hashicorp-capability-edges.yml
  title: HashiCorp Business Capability Map
  type: CapabilityMap
  url: capabilities/hashicorp-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://hashicorp.com
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: agent
  href: https://artifacts.apis.io/hashicorp/agentic-access/hashicorp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hashicorp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hashicorp/security/hashicorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hashicorp-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hashicorp
- group: start
  title: ''
  type: Portal
  url: https://developer.hashicorp.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hashicorp.com/tutorials
- group: operate
  title: ''
  type: Support
  url: https://support.hashicorp.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://discuss.hashicorp.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hashicorp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hashicorp.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hashicorp.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hashicorp.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashicorp
- group: commercial
  href: https://artifacts.apis.io/hashicorp/terms/hashicorp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hashicorp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hashicorp/privacy/hashicorp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hashicorp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hashicorp/eligibility/hashicorp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hashicorp-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hashicorp/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hashicorp/terraform-policy-agent
created: '2024-02-01'
description: HashiCorp is the infrastructure cloud company, helping organizations automate multi-cloud and hybrid environments with Infrastructure Lifecycle Management and Security Lifecycle Management. Their suite of products includes Vault, Terraform, Nomad, Consul, Vagrant, Boundary, and Packer.
finops:
- has_sources: true
  method: generated
  name: HashiCorp Finops
  primary_unit: managed-resource
  service_category: Infrastructure / DevOps Platform
  slug: hashicorp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hashicorp.png
json_structures:
- name: HashiCorp Structure
  property_count: 0
  slug: hashicorp-structure
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.terraform.io requiring an API key; 60 tools listed.
  name: Terraform MCP Server
  slug: terraform-mcp-server
modified: '2026-09-16'
name: HashiCorp
nav: Providers
network: true
overview: 'HashiCorp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Identity API, Secrets API, and 6 more. Tagged areas include Cloud, DevOps, Infrastructure, and Platform.


  The HashiCorp catalog on APIs.io includes 1 Spectral governance ruleset.


  HashiCorp''s developer surface includes CLI, changelog, developer portal, getting-started guide, support, engineering blog, and 32 more developer resources.'
plans:
- name: HashiCorp Plans Pricing
  plan_count: 6
  slug: hashicorp-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: HashiCorp Rate Limits
  slug: hashicorp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: HashiCorp API Rules
  rule_count: 36
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 6
  slug: hashicorp-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.5
  coverage:
    artifact_dirs: 35
    catalog_earned: 46.8
    catalog_earned_first_party: 8.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 35.5
    developer_ergonomics: 60.9
    discoverability: 51.7
    operational_transparency: 52.4
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hashicorp/hashicorp-2026-06-20T182530.png
security:
- kind: domain-security
  name: HashiCorp Domain Security
  slug: hashicorp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hashicorp
tags:
- Cloud
- DevOps
- Infrastructure
- Platform
website: https://hashicorp.com
---
