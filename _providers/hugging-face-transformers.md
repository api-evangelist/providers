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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 147
  human_in_the_loop: 2
  name: Hugging Face Transformers Agentic Access
  operation_count: 286
  slug: hugging-face-transformers-agentic-access
  summary_line: 286 operations · 147 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Open-source Python library that provides pretrained models, tokenizers, and pipelines for inference and fine-tuning across NLP, vision, audio, and multimodal tasks. The high-level pipeline API gives d
  name: Hugging Face Transformers Library
  slug: transformers-library
- description: Serverless inference API for running predictions against thousands of models hosted on the Hugging Face Hub. Supports NLP, computer vision, audio, and multimodal tasks through a unified HTTP interface
  name: Hugging Face Inference API
  slug: inference-api
- description: API for deploying and managing machine learning applications and demos using Gradio, Streamlit, or Docker on Hugging Face Spaces.
  name: Hugging Face Spaces API
  slug: spaces-api
- description: High-performance inference server for large language models with continuous batching, token streaming, tensor parallelism, and OpenAI-compatible chat completions endpoints.
  name: Text Generation Inference (TGI)
  slug: text-generation-inference
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: The following endpoints are for use with Agentic Provisioning Protocol.
  name: Hugging Face Transformers Agentic Provisioning API
  slug: hugging-face-transformers-agentic-provisioning-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: The following endpoints get information about your currently used user based on the passed token.
  name: Hugging Face Transformers Auth API
  slug: hugging-face-transformers-auth-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Git-free storage buckets for files, powered by Xet. Buckets provide simple file storage without git versioning.
  name: Hugging Face Transformers Buckets API
  slug: hugging-face-transformers-buckets-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 0
  description: Use Collections to group repositories from the Hub (Models, Datasets, Spaces and Papers) on a dedicated page. You can learn more about it in the Collections [guide](https://huggingface.co/docs/hub/col
  name: Hugging Face Transformers Collections API
  slug: hugging-face-transformers-collections-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 0
  description: Get information from all datasets on the Hub.
  name: Hugging Face Transformers Datasets API
  slug: hugging-face-transformers-datasets-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: The following endpoints manage discussions.
  name: Hugging Face Transformers Discussions API
  slug: hugging-face-transformers-discussions-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 1
  description: The following endpoints are for interacting with the Hub's documentation.
  name: Hugging Face Transformers Docs API
  slug: hugging-face-transformers-docs-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Manage inference endpoints.
  name: Hugging Face Transformers Inference Endpoints API
  slug: hugging-face-transformers-inference-endpoints-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 1
  description: The following endpoints manage jobs.
  name: Hugging Face Transformers Jobs API
  slug: hugging-face-transformers-jobs-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Get information from all kernels on the Hub.
  name: Hugging Face Transformers Kernels API
  slug: hugging-face-transformers-kernels-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 0
  description: Get information from all models on the Hub.
  name: Hugging Face Transformers Models API
  slug: hugging-face-transformers-models-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: The following endpoints fetch Hub notifications.
  name: Hugging Face Transformers Notifications API
  slug: hugging-face-transformers-notifications-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 3
  description: The following endpoints let you interact with Hub Organizations and their members.
  name: Hugging Face Transformers Orgs API
  slug: hugging-face-transformers-orgs-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 1
  description: The following endpoint gets information about papers.
  name: Hugging Face Transformers Papers API
  slug: hugging-face-transformers-papers-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 0
  description: The following endpoints help get information about models, datasets, and Spaces stored on the Hub.
  name: Hugging Face Transformers Repo Search API
  slug: hugging-face-transformers-repo-search-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: The following endpoints manage repository settings like creating and deleting a repository.
  name: Hugging Face Transformers Repos API
  slug: hugging-face-transformers-repos-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: The following endpoints manage resource groups. Resource groups are a Team or Enterprise feature.
  name: Hugging Face Transformers Resource Groups API
  slug: hugging-face-transformers-resource-groups-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: 'Use the SCIM API to control and manage your hub Enterprise organization manage members'' access. ## Authentication - Must be organization owner - Use Access token with write permission on organization '
  name: Hugging Face Transformers SCIM API
  slug: hugging-face-transformers-scim-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  conformant_ops: 1
  description: Get information from all Spaces on the Hub.
  name: Hugging Face Transformers Spaces API
  slug: hugging-face-transformers-spaces-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: Get information from SQL Console embeds from a dataset.
  name: Hugging Face Transformers Sql Console API
  slug: hugging-face-transformers-sql-console-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: User accounts are the base authoring entity on the Hub
  name: Hugging Face Transformers Users API
  slug: hugging-face-transformers-users-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: The following endpoints are for use with webhooks.
  name: Hugging Face Transformers Webhooks API
  slug: hugging-face-transformers-webhooks-api
- baseURL: https://api-inference.huggingface.co
  baseurl_source: declared
  description: The following endpoints are for use with OAuth.
  name: Hugging Face Transformers OAUTH API
  slug: hugging-face-transformers-oauth-api
artifact_total: 65
collections:
- collection_type: open
  name: Hub API Endpoints agentic-provisioning API
  slug: open-hugging-face-transformers-agentic-provisioning-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning auth API
  slug: open-hugging-face-transformers-auth-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning buckets API
  slug: open-hugging-face-transformers-buckets-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning collections API
  slug: open-hugging-face-transformers-collections-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning datasets API
  slug: open-hugging-face-transformers-datasets-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning discussions API
  slug: open-hugging-face-transformers-discussions-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning docs API
  slug: open-hugging-face-transformers-docs-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning inference-endpoints API
  slug: open-hugging-face-transformers-inference-endpoints-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning jobs API
  slug: open-hugging-face-transformers-jobs-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning kernels API
  slug: open-hugging-face-transformers-kernels-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning models API
  slug: open-hugging-face-transformers-models-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning notifications API
  slug: open-hugging-face-transformers-notifications-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning oauth API
  slug: open-hugging-face-transformers-oauth-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning orgs API
  slug: open-hugging-face-transformers-orgs-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning papers API
  slug: open-hugging-face-transformers-papers-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning repo-search API
  slug: open-hugging-face-transformers-repo-search-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning repos API
  slug: open-hugging-face-transformers-repos-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning resource-groups API
  slug: open-hugging-face-transformers-resource-groups-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning scim API
  slug: open-hugging-face-transformers-scim-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning spaces API
  slug: open-hugging-face-transformers-spaces-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning sql-console API
  slug: open-hugging-face-transformers-sql-console-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning users API
  slug: open-hugging-face-transformers-users-api
- collection_type: open
  name: Hub API Endpoints agentic-provisioning webhooks API
  slug: open-hugging-face-transformers-webhooks-api
- collection_type: open
  name: Hub API Endpoints
  slug: open-hugging-face-transformers
common:
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/rules/hugging-face-transformers-rules.yml
  title: ''
  type: Spectral
  url: rules/hugging-face-transformers-rules.yml
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/json-ld/hugging-face-transformers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hugging-face-transformers-context.jsonld
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/vocabulary/hugging-face-transformers-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hugging-face-transformers-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hugging-face-transformers/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.huggingface.co
- group: other
  href: https://artifacts.apis.io/hugging-face-transformers/hosts/hugging-face-transformers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hugging-face-transformers-hosts.yml
- group: build
  href: https://artifacts.apis.io/hugging-face-transformers/integrations/hugging-face-transformers-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hugging-face-transformers-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hugging-face-transformers/vendors/hugging-face-transformers-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hugging-face-transformers-vendors.yml
- group: build
  href: https://artifacts.apis.io/hugging-face-transformers/packages/hugging-face-transformers-packages.yml
  title: ''
  type: SDKs
  url: packages/hugging-face-transformers-packages.yml
- group: commercial
  href: https://artifacts.apis.io/hugging-face-transformers/plans/hugging-face-transformers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hugging-face-transformers-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hugging-face-transformers/rate-limits/hugging-face-transformers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hugging-face-transformers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hugging-face-transformers/finops/hugging-face-transformers-finops.yml
  title: ''
  type: FinOps
  url: finops/hugging-face-transformers-finops.yml
- group: other
  href: https://artifacts.apis.io/hugging-face-transformers/capabilities/hugging-face-transformers-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/hugging-face-transformers-capability-edges.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/huggingface/transformers/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/huggingface/transformers/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/huggingface/transformers/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/huggingface/transformers/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/huggingface/transformers/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/hugging-face-transformers/agentic-access/hugging-face-transformers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hugging-face-transformers-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hugging-face-transformers/security/hugging-face-transformers-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hugging-face-transformers-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hugging-face-transformers/security/hugging-face-transformers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hugging-face-transformers-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hugging-face-transformers/authentication/hugging-face-transformers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hugging-face-transformers-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hugging-face-transformers/scopes/hugging-face-transformers-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hugging-face-transformers-scopes.yml
- group: build
  href: https://artifacts.apis.io/hugging-face-transformers/packages/hugging-face-transformers-packages.yml
  title: ''
  type: Packages
  url: packages/hugging-face-transformers-packages.yml
- group: agent
  href: https://artifacts.apis.io/hugging-face-transformers/well-known/hugging-face-transformers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hugging-face-transformers-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hugging-face-transformers/well-known/hugging-face-transformers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hugging-face-transformers-security.txt
- group: agent
  href: https://artifacts.apis.io/hugging-face-transformers/mcp/hugging-face-transformers-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hugging-face-transformers-mcp.yml
- group: other
  href: https://artifacts.apis.io/hugging-face-transformers/overlays/hugging-face-transformers-hub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hugging-face-transformers-hub-overlay.yaml
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/conformance/hugging-face-transformers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hugging-face-transformers-conformance.yml
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/errors/hugging-face-transformers-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hugging-face-transformers-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/lifecycle/hugging-face-transformers-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hugging-face-transformers-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/conventions/hugging-face-transformers-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hugging-face-transformers-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hugging-face-transformers/changelog/hugging-face-transformers-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hugging-face-transformers-changelog.yml
- group: build
  href: https://artifacts.apis.io/hugging-face-transformers/cli/hugging-face-transformers-cli.yml
  title: ''
  type: CLI
  url: cli/hugging-face-transformers-cli.yml
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/components/hugging-face-transformers-components.yml
  title: ''
  type: Components
  url: components/hugging-face-transformers-components.yml
- group: design
  href: https://artifacts.apis.io/hugging-face-transformers/data-model/hugging-face-transformers-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hugging-face-transformers-data-model.yml
- group: company
  title: ''
  type: Website
  url: https://huggingface.co
- group: company
  title: ''
  type: Blog
  url: https://huggingface.co/blog
- group: docs
  title: ''
  type: Documentation
  url: https://huggingface.co/docs
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/hugging-face
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huggingface
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/huggingface
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/huggingface
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/HuggingFace
- group: commercial
  title: ''
  type: TermsOfService
  url: https://huggingface.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huggingface.co/privacy
- group: start
  title: ''
  type: Signup
  url: https://huggingface.co/join
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/huggingface/transformers-to-mlx
- group: commercial
  href: https://artifacts.apis.io/hugging-face-transformers/terms/hugging-face-transformers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hugging-face-transformers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hugging-face-transformers/privacy/hugging-face-transformers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hugging-face-transformers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hugging-face-transformers/eligibility/hugging-face-transformers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hugging-face-transformers-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hugging-face-transformers/ai-preferences/hugging-face-transformers-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hugging-face-transformers-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hugging-face-transformers/data-license/hugging-face-transformers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hugging-face-transformers-data-license.yml
created: '2024'
description: Hugging Face is a leading AI company that builds open-source tools and services for natural language processing, computer vision, audio, and multimodal machine learning. The Transformers library offers thousands of pretrained models and pipelines that enable developers to perform tasks such as text generation, classification, translation, summarization, speech recognition, and image analysis. Hugging Face also provides hosted inference APIs, model hosting, and a collaborative hub where the community shares models, datasets, and demos. Through its open-source ethos and commercial offerings, Hugging Face aims to democratize AI and accelerate the development of responsible, scalable machine learning applications across research and industry.
finops:
- has_sources: true
  method: derived
  name: Hugging Face Transformers Finops
  primary_unit: tb public repositories
  service_category: ''
  slug: hugging-face-transformers-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hugging-face-transformers.png
json_schemas:
- name: RepoId
  property_count: 2
  slug: hugging-face-transformers-repo-id
jsonld:
- class_count: 1
  name: Hugging Face Transformers Context
  property_count: 2
  slug: hugging-face-transformers-context
layout: provider
mcp_servers:
- description: Remote MCP server at huggingface.co; 4 tools listed.
  name: Hugging Face Transformers MCP Server
  slug: hugging-face
modified: '2026-06-20'
name: Hugging Face Transformers
nav: Providers
network: true
overview: 'Hugging Face Transformers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Agentic Provisioning API, Auth API, Buckets API, and 24 more. Tagged areas include Artificial Intelligence, Computer Vision, Deep Learning, Machine Learning, and Natural Language Processing.


  The Hugging Face Transformers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hugging Face Transformers'' developer surface includes authentication, changelog, CLI, engineering blog, documentation, YouTube channel, signup flow, and 46 more developer resources.'
plans:
- name: Hugging Face Transformers Plans Pricing
  plan_count: 14
  slug: hugging-face-transformers-plans-pricing
- name: Hugging Face Transformers Price Estimates
  plan_count: 0
  slug: hugging-face-transformers-price-estimates
random_paper: 4
rate_limits:
- limit_count: 5
  name: Hugging Face Transformers Rate Limits
  slug: hugging-face-transformers-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Hugging Face Transformers API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 11
  slug: hugging-face-transformers-rules
scopes:
- name: Hugging Face Transformers Scopes
  scope_count: 15
  slug: hugging-face-transformers-scopes
  summary_line: 15 scopes · authorizationCode/deviceCode
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.33
      facet: regulatory
      mean: 15.1
      score: 37.3
      weight: 0.15
    - against: base
      contribution: 4.16
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 58.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.33
  coverage:
    artifact_dirs: 46
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.4
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 52.9
    discoverability: 60.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 100.0
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/hugging-face-transformers/hugging-face-transformers-2026-06-20T182926.png
security:
- kind: authentication
  name: Hugging Face Transformers Authentication
  slug: hugging-face-transformers-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Hugging Face Transformers Domain Security
  slug: hugging-face-transformers-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hugging Face Transformers Vulnerability Disclosure
  slug: hugging-face-transformers-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: transformers-to-mlx
  slug: transformers-to-mlx
slug: hugging-face-transformers
tags:
- Artificial Intelligence
- Computer Vision
- Deep Learning
- Machine Learning
- Natural Language Processing
- Open Source
- Transformers
website: https://huggingface.co
---
