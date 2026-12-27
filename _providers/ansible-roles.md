---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Ansible Roles Agentic Access
  operation_count: 18
  slug: ansible-roles-agentic-access
  summary_line: 18 operations · 3 acting
api_count: 1
apis:
- description: The Ansible Galaxy v1 and v2 REST API enables searching, discovering, and downloading Ansible roles contributed by the community. Supports searching roles by keyword, author, or tag; retrieving role d
  name: Ansible Galaxy Roles API
  slug: ansible-galaxy-roles-api
- description: The Ansible Galaxy v3 API provides enhanced support for Ansible collections — the modern packaging format that bundles roles, modules, plugins, and documentation together. Supports listing, searching,
  name: Ansible Galaxy Collections API
  slug: ansible-galaxy-collections-api
- description: The Red Hat Ansible Automation Hub provides certified and partner-validated Ansible collections and roles for enterprise use. The API enables access to Red Hat-certified content with SLA-backed qualit
  name: Ansible Automation Hub Roles API
  slug: ansible-automation-hub-roles-api
- baseURL: https://galaxy.ansible.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The Ansible Galaxy Roles & Collections API API from Ansible Roles — 2 operation(s) for ansible galaxy roles & collections api.
  name: Ansible Roles Ansible Galaxy Roles & Collections API
  slug: ansible-roles-ansible-galaxy-roles-collections-api-api
- baseURL: https://galaxy.ansible.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: Modern v3 collections (Galaxy NG / Pulp).
  name: Ansible Roles Collections API
  slug: ansible-roles-collections-api
- baseURL: https://galaxy.ansible.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: Track role import job status.
  name: Ansible Roles Imports API
  slug: ansible-roles-imports-api
- baseURL: https://galaxy.ansible.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: Legacy v1 namespaces (mapped from GitHub orgs/users).
  name: Ansible Roles Namespaces API
  slug: ansible-roles-namespaces-api
- baseURL: https://galaxy.ansible.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: Legacy v1 community roles API.
  name: Ansible Roles API
  slug: ansible-roles-roles-api
- baseURL: https://galaxy.ansible.com/api/v1/
  baseurl_source: declared
  description: Trigger legacy content sync.
  name: Ansible Roles Sync API
  slug: ansible-roles-sync-api
- baseURL: https://galaxy.ansible.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: Legacy v1 users API.
  name: Ansible Roles Users API
  slug: ansible-roles-users-api
artifact_total: 44
collections:
- collection_type: open
  name: Ansible Galaxy Roles & Collections Ansible Galaxy Roles & Collections API API
  slug: open-ansible-roles-ansible-galaxy-roles-collections-api-api
- collection_type: open
  name: Ansible Galaxy Roles & Ansible Galaxy Roles & API Collections API
  slug: open-ansible-roles-collections-api
- collection_type: open
  name: Ansible Galaxy Roles & Collections Ansible Galaxy Roles & Collections API Imports API
  slug: open-ansible-roles-imports-api
- collection_type: open
  name: Ansible Galaxy Roles & Collections Ansible Galaxy Roles & Collections API Namespaces API
  slug: open-ansible-roles-namespaces-api
- collection_type: open
  name: Ansible Galaxy & Collections Ansible Galaxy & Collections API Roles API
  slug: open-ansible-roles-roles-api
- collection_type: open
  name: Ansible Galaxy Roles & Collections Ansible Galaxy Roles & Collections API Sync API
  slug: open-ansible-roles-sync-api
- collection_type: open
  name: Ansible Galaxy Roles & Collections Ansible Galaxy Roles & Collections API Users API
  slug: open-ansible-roles-users-api
- collection_type: open
  name: Ansible Galaxy Roles & Collections API
  slug: open-ansible-roles
common:
- group: other
  href: https://artifacts.apis.io/ansible-roles/capabilities/ansible-roles-capability-edges.yml
  title: Ansible Roles Business Capability Map
  type: CapabilityMap
  url: capabilities/ansible-roles-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ansible-roles/plans/ansible-roles-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ansible-roles-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ansible-roles/rate-limits/ansible-roles-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ansible-roles-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ansible-roles/finops/ansible-roles-finops.yml
  title: ''
  type: FinOps
  url: finops/ansible-roles-finops.yml
- group: company
  title: ''
  type: Website
  url: https://ansible.com
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ansible/galaxy/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ansible/galaxy/blob/devel/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ansible/galaxy/blob/devel/CONTRIBUTING.rst
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/ansible/galaxy/blob/devel/LICENSE
- group: agent
  href: https://artifacts.apis.io/ansible-roles/agentic-access/ansible-roles-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ansible-roles-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ansible-roles/security/ansible-roles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansible-roles-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ansible-roles/authentication/ansible-roles-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ansible-roles-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ansible.com/ansible/latest/galaxy/user_guide.html
- group: auth
  title: ''
  type: Authentication
  url: https://galaxy.ansible.com/docs/authentication/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ansible/galaxy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ansible
- group: docs
  title: Role Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ansible-roles/refs/heads/main/json-schema/ansible-roles-role-schema.json
- group: docs
  title: Collection Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ansible-roles/refs/heads/main/json-schema/ansible-roles-collection-schema.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ansible-roles/refs/heads/main/vocabulary/ansible-roles-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/ansible-roles/terms/ansible-roles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ansible-roles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ansible-roles/eligibility/ansible-roles-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ansible-roles-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ansible-roles/ai-preferences/ansible-roles-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ansible-roles-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ansible-roles/data-license/ansible-roles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ansible-roles-data-license.yml
created: '2024-01-01'
description: A curated collection of APIs and resources for discovering, managing, and consuming Ansible roles — the primary unit of reusable automation content in the Ansible ecosystem. Covers the Galaxy and Automation Hub APIs for role discovery, download, and publishing, as well as the Ansible Collections framework that has extended the role model into full-featured content packages.
examples:
- key_count: 13
  name: Ansible Roles Collection Example
  slug: ansible-roles-collection-example
- key_count: 15
  name: Ansible Roles Role Example
  slug: ansible-roles-role-example
features:
- description: Search Galaxy for community-contributed roles by keyword, author, namespace, or tag to find reusable automation content.
  name: Role Search and Discovery
- description: Bundle roles, modules, plugins, and documentation into distributable collection packages versioned and published via the Galaxy API.
  name: Collection Packaging
- description: Access specific versions of roles and collections, enabling pinned dependency management in Ansible projects.
  name: Version Management
- description: Access Red Hat-certified and partner-validated Ansible collections with enterprise-grade quality assurance via Automation Hub.
  name: Certified Content
- description: Manage author namespaces on Galaxy to publish and maintain role and collection content under a consistent identity.
  name: Namespace Management
finops:
- has_sources: false
  method: generated
  name: Ansible Roles Finops
  primary_unit: request
  service_category: API
  slug: ansible-roles-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ansible-roles.png
integrations:
- description: Use roles discovered via the Galaxy API directly in Ansible playbooks with the roles directive or include_role task.
  name: Ansible Playbooks
- description: Synchronize collections from Galaxy or Automation Hub into Ansible Automation Platform for use in job templates.
  name: Ansible Automation Platform
- description: Define role and collection dependencies in requirements.yml and install them automatically via ansible-galaxy CLI using the API.
  name: Requirements Files
json_schemas:
- name: Collection
  property_count: 13
  slug: ansible-roles-collection
- name: Role
  property_count: 15
  slug: ansible-roles-role
json_structures:
- name: Ansible Roles Collection Structure
  property_count: 13
  slug: ansible-roles-collection-structure
- name: Ansible Roles Role Structure
  property_count: 15
  slug: ansible-roles-role-structure
jsonld:
- class_count: 4
  name: Ansible Roles Context
  property_count: 16
  slug: ansible-roles-context
layout: provider
modified: '2026-09-16'
name: Ansible Roles
nav: Providers
network: true
overview: 'Ansible Roles publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Ansible Galaxy Roles & Collections API, Collections API, Imports API, and 7 more. Tagged areas include Ansible, Automation, Collection, Configuration Management, and DevOps.


  The Ansible Roles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ansible Roles'' developer surface includes authentication, getting-started guide, and 23 more developer resources.'
plans:
- name: Ansible Roles Plans Pricing
  plan_count: 3
  slug: ansible-roles-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Ansible Roles Rate Limits
  slug: ansible-roles-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ansible Roles — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ansible-roles-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: base
      contribution: 2.63
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 55.8
    developer_ergonomics: 33.7
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ansible-roles/ansible-roles-2026-06-20T172023.png
security:
- kind: authentication
  name: Ansible Roles Authentication
  slug: ansible-roles-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ansible Roles Domain Security
  slug: ansible-roles-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ansible-roles
tags:
- Ansible
- Automation
- Collection
- Configuration Management
- DevOps
- Infrastructure as Code
- Roles
use_cases:
- description: Discover and install community roles from Galaxy to avoid reinventing automation logic for common tasks like nginx, MySQL, or Kubernetes setup.
  name: Role Reuse Across Projects
- description: Use Red Hat-certified collections from Automation Hub in production environments where quality assurance and support are required.
  name: Certified Enterprise Automation
- description: Publish internal roles and collections to a private Automation Hub instance for controlled distribution within an organization.
  name: Private Content Distribution
- description: Pin role and collection versions in requirements.yml files and install them via the Galaxy API in CI/CD pipelines.
  name: Dependency Management
website: https://ansible.com
---
