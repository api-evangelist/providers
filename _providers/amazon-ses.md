---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 154
  human_in_the_loop: 3
  name: Amazon SES Agentic Access
  operation_count: 235
  slug: amazon-ses-agentic-access
  summary_line: 235 operations · 154 acting · 3 human-in-the-loop
api_count: 31
apis:
- description: Official AWS documentation for Amazon Simple Email Service, providing comprehensive guides, API references, and tutorials for email sending and management.
  name: Amazon SES Documentation
  slug: amazon-ses-documentation
- description: The OpenAPI definition for the Amazon SES API, describing all available operations for sending emails, managing identities, contact lists, and email templates.
  name: Amazon SES OpenAPI
  slug: amazon-ses-openapi
- description: The APIs.guru maintained OpenAPI definition for the Amazon SES API.
  name: Amazon SES OpenAPI (APIs.guru)
  slug: amazon-ses-openapi-apis-guru
- description: JSON Schema definitions for the Amazon SES API request and response objects.
  name: Amazon SES JSON Schema
  slug: amazon-ses-json-schema
- description: JSON-LD context document for Amazon SES API resources providing semantic linked data mappings.
  name: Amazon SES JSON-LD Context
  slug: amazon-ses-json-ld-context
- description: Pricing details for Amazon SES including email sending, receiving, and additional features.
  name: Amazon SES Pricing
  slug: amazon-ses-pricing
- description: Getting started guide for Amazon SES, helping new users set up and begin sending emails.
  name: Amazon SES Getting Started
  slug: amazon-ses-getting-started
- description: Frequently asked questions about Amazon SES covering features, pricing, deliverability, and compliance.
  name: Amazon SES FAQ
  slug: amazon-ses-faq
- description: Comprehensive user guide for Amazon SES covering all features and best practices for email communication.
  name: Amazon SES User Guide
  slug: amazon-ses-user-guide
- description: Complete API reference documentation for Amazon SES with detailed descriptions of all operations, parameters, and data types.
  name: Amazon SES API Reference
  slug: amazon-ses-api-reference
- description: AWS CLI reference for Amazon SES, providing command-line access to all SES operations.
  name: Amazon SES CLI Reference
  slug: amazon-ses-cli-reference
- description: Security documentation for Amazon SES covering authentication, authorization, and encryption.
  name: Amazon SES Security
  slug: amazon-ses-security
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Email API from Amazon SES — 60 operation(s) for email.
  name: Amazon SES Email API
  phrasing_intents:
  - id: BatchGetMetricData
    intent: Pull batches of sending metrics
    question: Can I fetch several sending metric queries, like sends and bounces, in one request?
  - id: CreateConfigurationSet
    intent: Create a configuration set
    question: How do I create a new group of sending rules to apply to the emails I send?
  - id: CreateContactList
    intent: Create a contact list
    question: How do I set up a new contact list with subscription topics?
  - id: ListContactLists
    intent: List all contact lists
    question: What contact lists do I have set up for subscription management?
  - id: CreateCustomVerificationEmailTemplate
    intent: Create a custom verification email template
    question: Can I brand the email people get when I verify their address, with my own subject and redirect pages?
  - id: ListCustomVerificationEmailTemplates
    intent: List custom verification email templates
    question: Which custom verification email templates have I created in this region?
  - id: CreateDedicatedIpPool
    intent: Create a dedicated IP pool
    question: How do I create a new pool to group my dedicated sending IP addresses?
  - id: ListDedicatedIpPools
    intent: List dedicated IP pools
    question: What dedicated IP pools do I have in this region?
  phrasing_ops: 73
  slug: amazon-ses-email-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Addon Instance API from Amazon SES — 4 operation(s) for ses addon instance.
  name: Amazon SES Ses Addon Instance API
  phrasing_intents:
  - id: CreateAddonInstance
    intent: Create an Add-on instance for a subscription
    question: How do I create an Add-on instance for an SES subscription?
  - id: GetAddonInstance
    intent: Get an Add-on instance
    question: What subscription and state does an Add-on instance belong to?
  - id: DeleteAddonInstance
    intent: Delete an Add-on instance
    question: How do I delete an Add-on instance?
  - id: ListAddonInstances
    intent: List Add-on instances in my account
    question: Which Add-on instances exist in my account?
  phrasing_ops: 4
  slug: amazon-ses-addon-instance-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Addon Subscription API from Amazon SES — 4 operation(s) for ses addon subscription.
  name: Amazon SES Ses Addon Subscription API
  phrasing_intents:
  - id: CreateAddonSubscription
    intent: Subscribe to an Add On
    question: How do I accept the terms of an Add On and start using it?
  - id: GetAddonSubscription
    intent: Get an Add On subscription
    question: What are the details of one Add On subscription?
  - id: DeleteAddonSubscription
    intent: Delete an Add On subscription
    question: How do I cancel my subscription to an Add On?
  - id: ListAddonSubscriptions
    intent: List Add On subscriptions
    question: Which Add On subscriptions do I have?
  phrasing_ops: 4
  slug: amazon-ses-addon-subscription-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Address List API from Amazon SES — 4 operation(s) for ses address list.
  name: Amazon SES Ses Address List API
  phrasing_intents:
  - id: CreateAddressList
    intent: Create an address list
    question: How do I create a list of email addresses I can send to?
  - id: GetAddressList
    intent: Get an address list
    question: What addresses are in a given address list?
  - id: DeleteAddressList
    intent: Delete an address list
    question: How do I remove an address list I no longer use?
  - id: ListAddressLists
    intent: List address lists
    question: Which address lists exist in my account?
  phrasing_ops: 4
  slug: amazon-ses-address-list-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Address List Import Job API from Amazon SES — 5 operation(s) for ses address list import job.
  name: Amazon SES Ses Address List Import Job API
  phrasing_intents:
  - id: CreateAddressListImportJob
    intent: Import contacts into an address list
    question: How do I load a CSV of contacts into an address list?
  - id: GetAddressListImportJob
    intent: Get an address list import job
    question: Has my address list import job finished?
  - id: ListAddressListImportJobs
    intent: List import jobs for an address list
    question: Which import jobs have run on an address list?
  - id: StartAddressListImportJob
    intent: Start an address list import job
    question: How do I kick off an import of my email addresses into an address list?
  - id: StopAddressListImportJob
    intent: Stop an address list import job
    question: How do I halt an address list import job that is still running?
  phrasing_ops: 5
  slug: amazon-ses-address-list-import-job-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Archive API from Amazon SES — 5 operation(s) for ses archive.
  name: Amazon SES Ses Archive API
  phrasing_intents:
  - id: CreateArchive
    intent: Create an email archive
    question: How do I create a new archive to store and retain emails?
  - id: GetArchive
    intent: Get an email archive
    question: What are the current details and state of an email archive?
  - id: UpdateArchive
    intent: Update an email archive
    question: Can I rename an existing email archive?
  - id: DeleteArchive
    intent: Delete an email archive
    question: What happens to emails in an archive once I delete it?
  - id: ListArchives
    intent: List email archives
    question: Which email archives exist in my account?
  phrasing_ops: 5
  slug: amazon-ses-archive-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Archive Export API from Amazon SES — 4 operation(s) for ses archive export.
  name: Amazon SES Ses Archive Export API
  phrasing_intents:
  - id: GetArchiveExport
    intent: Get an email archive export job
    question: Has my email archive export finished?
  - id: ListArchiveExports
    intent: List email archive export jobs
    question: Which archive export jobs have run on an archive?
  - id: StartArchiveExport
    intent: Export emails from an archive
    question: How do I export emails from an archive to S3?
  - id: StopArchiveExport
    intent: Stop an email archive export
    question: How do I cancel an archive export that is still in progress?
  phrasing_ops: 4
  slug: amazon-ses-archive-export-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Archive Search API from Amazon SES — 3 operation(s) for ses archive search.
  name: Amazon SES Ses Archive Search API
  phrasing_intents:
  - id: GetArchiveSearch
    intent: Get an email archive search job
    question: Has my archive search finished?
  - id: StartArchiveSearch
    intent: Search emails in an archive
    question: How do I search emails in an archive for a date range?
  - id: StopArchiveSearch
    intent: Stop an email archive search
    question: How do I cancel an archive search that is still running?
  phrasing_ops: 3
  slug: amazon-ses-archive-search-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Configuration Set Tracking Option API from Amazon SES — 3 operation(s) for ses configuration set tracking option.
  name: Amazon SES Ses Configuration Set Tracking Option API
  phrasing_intents:
  - id: CreateConfigurationSetTrackingOptions
    intent: Associate a custom domain with a configuration set
    question: How do I start tracking opens and clicks on my own subdomain?
  - id: DeleteConfigurationSetTrackingOptions
    intent: Remove a custom domain from a configuration set
    question: How do I stop tracking opens and clicks on my own domain?
  - id: UpdateConfigurationSetTrackingOptions
    intent: Change a configuration set's tracking domain
    question: Can I switch an existing configuration set to a different tracking domain?
  phrasing_ops: 3
  slug: amazon-ses-configuration-set-tracking-option-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Identity Policy API from Amazon SES — 4 operation(s) for ses identity policy.
  name: Amazon SES Ses Identity Policy API
  phrasing_intents:
  - id: DeleteIdentityPolicy
    intent: Delete a sending authorization policy
    question: How do I revoke a sender's authorization for my domain?
  - id: GetIdentityPolicies
    intent: Get sending authorization policies
    question: What does each sending authorization policy on my domain contain?
  - id: ListIdentityPolicies
    intent: List sending authorization policies
    question: Which sender policies are attached to my domain?
  - id: PutIdentityPolicy
    intent: Add or update a sending authorization policy
    question: How do I let another sender use my domain?
  phrasing_ops: 4
  slug: amazon-ses-identity-policy-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Ingress Point API from Amazon SES — 5 operation(s) for ses ingress point.
  name: Amazon SES Ses Ingress Point API
  phrasing_intents:
  - id: CreateIngressPoint
    intent: Create an ingress endpoint for inbound email
    question: How do I set up an inbound email endpoint for my SES mailbox?
  - id: GetIngressPoint
    intent: Get an ingress endpoint's configuration
    question: What rule set and traffic policy is attached to my ingress endpoint?
  - id: UpdateIngressPoint
    intent: Update an ingress endpoint's configuration
    question: How do I change the rule set on an existing ingress endpoint?
  - id: DeleteIngressPoint
    intent: Delete an ingress endpoint
    question: How do I remove an inbound email endpoint I no longer need?
  - id: ListIngressPoints
    intent: List all ingress endpoints
    question: Which inbound email endpoints do I have provisioned?
  phrasing_ops: 5
  slug: amazon-ses-ingress-point-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Operations API from Amazon SES — 47 operation(s) for ses operations.
  name: Amazon SES Ses Operations API
  phrasing_intents:
  - id: CloneReceiptRuleSet
    intent: Clone a receipt rule set
    question: How do I duplicate an existing receipt rule set?
  - id: ReorderReceiptRuleSet
    intent: Reorder a receipt rule set
    question: How do I change the order of rules in a receipt rule set?
  - id: VerifyDomainDkim
    intent: Get DKIM tokens for a domain
    question: How do I get the DKIM tokens to verify a domain for Easy DKIM?
  - id: VerifyDomainIdentity
    intent: Verify a domain identity
    question: How do I verify a domain so I can send email from it?
  - id: VerifyEmailAddress
    intent: Verify an email address (deprecated)
    question: Is there a deprecated way to verify an email address?
  - id: VerifyEmailIdentity
    intent: Verify an email address
    question: How do I verify a new email address so I can send from it?
  - id: DescribeConfigurationSet
    intent: Describe a configuration set
    question: What are the details of a configuration set?
  - id: DeleteIdentity
    intent: Delete a verified identity
    question: How do I stop sending email from a domain or address?
  phrasing_ops: 47
  slug: amazon-ses-operations-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Receipt Filter API from Amazon SES — 3 operation(s) for ses receipt filter.
  name: Amazon SES Ses Receipt Filter API
  phrasing_intents:
  - id: CreateReceiptFilter
    intent: Create an IP address filter
    question: How do I block traffic from a specific IP address range?
  - id: DeleteReceiptFilter
    intent: Delete an IP address filter
    question: How do I remove an IP filter I no longer need?
  - id: ListReceiptFilters
    intent: List IP address filters for receiving email
    question: Which IP address filters are set up on our SES account in this region?
  phrasing_ops: 3
  slug: amazon-ses-receipt-filter-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Receipt Rule API from Amazon SES — 4 operation(s) for ses receipt rule.
  name: Amazon SES Ses Receipt Rule API
  phrasing_intents:
  - id: CreateReceiptRule
    intent: Add a receipt rule to a rule set
    question: How do I add a new rule to an existing receipt rule set?
  - id: DeleteReceiptRule
    intent: Delete a receipt rule
    question: How do I remove a rule from a receipt rule set?
  - id: DescribeReceiptRule
    intent: Get a receipt rule's details
    question: What actions and targets does a specific receipt rule have?
  - id: UpdateReceiptRule
    intent: Update a receipt rule
    question: How do I change the actions of an existing receipt rule?
  phrasing_ops: 4
  slug: amazon-ses-receipt-rule-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Receipt Rule Set API from Amazon SES — 4 operation(s) for ses receipt rule set.
  name: Amazon SES Ses Receipt Rule Set API
  phrasing_intents:
  - id: CreateReceiptRuleSet
    intent: Create a receipt rule set
    question: How do I create a new rule set to filter incoming mail?
  - id: DeleteReceiptRuleSet
    intent: Delete a receipt rule set
    question: How do I remove a rule set I no longer use?
  - id: DescribeReceiptRuleSet
    intent: Describe a receipt rule set
    question: What rules are in a particular receipt rule set?
  - id: ListReceiptRuleSets
    intent: List receipt rule sets
    question: Which receipt rule sets exist in my account?
  phrasing_ops: 4
  slug: amazon-ses-receipt-rule-set-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Relay API from Amazon SES — 5 operation(s) for ses relay.
  name: Amazon SES Ses Relay API
  phrasing_intents:
  - id: CreateRelay
    intent: Create an email relay
    question: How do I relay incoming emails to my own SMTP server?
  - id: GetRelay
    intent: Get an email relay
    question: What server and port does a relay use?
  - id: UpdateRelay
    intent: Update an email relay
    question: How do I change the server a relay forwards to?
  - id: DeleteRelay
    intent: Delete an email relay
    question: How do I stop relaying emails by removing a relay?
  - id: ListRelays
    intent: List email relays
    question: Which relays have I set up for incoming email?
  phrasing_ops: 5
  slug: amazon-ses-relay-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Rule Set API from Amazon SES — 5 operation(s) for ses rule set.
  name: Amazon SES Ses Rule Set API
  phrasing_intents:
  - id: CreateRuleSet
    intent: Create a rule set for email filtering
    question: How do I create a new rule set to filter incoming mail?
  - id: GetRuleSet
    intent: Get a rule set's rules
    question: What rules are in a particular rule set?
  - id: UpdateRuleSet
    intent: Update a rule set's rules
    question: Can I replace the rules in an existing rule set?
  - id: DeleteRuleSet
    intent: Delete a rule set
    question: How do I delete a rule set I no longer use?
  - id: ListRuleSets
    intent: List my rule sets
    question: Which rule sets exist in my account?
  phrasing_ops: 5
  slug: amazon-ses-rule-set-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Template API from Amazon SES — 5 operation(s) for ses template.
  name: Amazon SES Ses Template API
  phrasing_intents:
  - id: CreateTemplate
    intent: Create an email template
    question: How do I save a reusable email template for sending personalized messages?
  - id: DeleteTemplate
    intent: Delete an email template
    question: How do I remove an email template I no longer send?
  - id: GetTemplate
    intent: Get an email template
    question: What subject, HTML and text does a saved template contain?
  - id: ListTemplates
    intent: List email templates
    question: Which email templates do I have in my account?
  - id: UpdateTemplate
    intent: Update an email template
    question: How do I change the subject or body of an existing template?
  phrasing_ops: 5
  slug: amazon-ses-template-api
- baseURL: https://email.{region}.amazonaws.com
  baseurl_source: declared
  description: The Ses Traffic Policy API from Amazon SES — 5 operation(s) for ses traffic policy.
  name: Amazon SES Ses Traffic Policy API
  phrasing_intents:
  - id: CreateTrafficPolicy
    intent: Create a traffic policy
    question: How do I block messages that exceed a certain size?
  - id: GetTrafficPolicy
    intent: Get a traffic policy
    question: What conditions and default action does a traffic policy use?
  - id: UpdateTrafficPolicy
    intent: Update a traffic policy
    question: Can I change the default action of an existing traffic policy?
  - id: DeleteTrafficPolicy
    intent: Delete a traffic policy
    question: How do I remove a traffic policy?
  - id: ListTrafficPolicies
    intent: List traffic policies
    question: Which traffic policies are configured?
  phrasing_ops: 5
  slug: amazon-ses-traffic-policy-api
artifact_total: 176
asyncapis:
- description: ''
  name: Amazon Ses Events
  slug: amazon-ses-events
collections:
- collection_type: open
  name: Amazon SES Amazon Simple Email Service (SES) Contact Lists API
  slug: open-amazon-ses-contact-lists-api
- collection_type: open
  name: Amazon SES Amazon Simple Email Service (SES) Contact Lists Email Sending API
  slug: open-amazon-ses-email-sending-api
- collection_type: open
  name: Amazon SES Amazon Simple Email Service (SES) Contact Lists Identities API
  slug: open-amazon-ses-identities-api
- collection_type: open
  name: Amazon SES Amazon Simple Email Service (SES) Contact Lists Templates API
  slug: open-amazon-ses-templates-api
- collection_type: open
  name: Amazon SES Amazon Simple Email Service (SES)
  slug: open-amazon-ses
common:
- group: other
  href: https://artifacts.apis.io/amazon-ses/capabilities/amazon-ses-capability-edges.yml
  title: Amazon SES Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-ses-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/rules/amazon-ses-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ses-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/rules/amazon-ses-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ses-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/rules/amazon-ses-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ses-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/vocabulary/amazon-ses-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ses-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ses/lifecycle/amazon-ses-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-ses-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/amazon-ses/hosts/amazon-ses-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-ses-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-ses/integrations/amazon-ses-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-ses-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-ses/vendors/amazon-ses-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-ses-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-ses/overview
- group: agent
  href: https://artifacts.apis.io/amazon-ses/agentic-access/amazon-ses-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-ses-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ses/security/amazon-ses-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-ses-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ses/security/amazon-ses-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-ses-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ses/security/amazon-ses-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-ses-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ses/skills/_index.yml
  title: Amazon SES Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Amazon SES Agent Skills (provider repository)
  type: AgentSkill
  url: https://github.com/amazon-ses/skills
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aws.amazon.com/ses/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/ses/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/ses/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/ses/latest/APIReference-V2/Welcome.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/ses/latest/dg/send-email-getting-started.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/ses/pricing/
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
  url: https://aws.amazon.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/messaging-and-targeting/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/ses/
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: knowledge-center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-ses
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-ses/json-ld/amazon-ses-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-ses-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-ses/json-ld/amazon-ses-emailmessage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-ses-emailmessage-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-ses/json-ld/amazon-ses-openapi-email-message-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-ses-openapi-email-message-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-ses/json-schema/amazon-ses-emailmessage-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-ses-emailmessage-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-ses/json-schema/amazon-ses-openapi-email-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-ses-openapi-email-message-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-ses/json-structure/amazon-ses-emailmessage-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-ses-emailmessage-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-ses/json-structure/amazon-ses-openapi-email-message-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-ses-openapi-email-message-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-ses/examples/amazon-ses-emailmessage-example.json
  title: ''
  type: Examples
  url: examples/amazon-ses-emailmessage-example.json
- group: build
  href: https://artifacts.apis.io/amazon-ses/examples/amazon-ses-openapi-email-message-example.json
  title: ''
  type: Examples
  url: examples/amazon-ses-openapi-email-message-example.json
- group: design
  href: https://artifacts.apis.io/amazon-ses/rules/amazon-ses-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-ses-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/vocabulary/amazon-ses-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ses-vocabulary.yaml
- group: docs
  href: https://artifacts.apis.io/amazon-ses/openapi/_superseded/amazon-ses-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_superseded/amazon-ses-openapi.yml
- group: docs
  href: https://artifacts.apis.io/amazon-ses/openapi/_superseded/amazon-ses-sesv2-openapi.yml
  title: Amazon SES v2 OpenAPI (86 operations)
  type: OpenAPI
  url: openapi/_superseded/amazon-ses-sesv2-openapi.yml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace/
- group: build
  href: https://artifacts.apis.io/amazon-ses/packages/amazon-ses-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-ses-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-ses/packages/amazon-ses-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-ses-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-ses/cli/amazon-ses-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-ses-cli.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ses/authentication/amazon-ses-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-ses-authentication.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/conventions/amazon-ses-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-ses-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/errors/amazon-ses-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ses-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/data-model/amazon-ses-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-ses-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/lifecycle/amazon-ses-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-ses-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ses/changelog/amazon-ses-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-ses-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/conformance/amazon-ses-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-ses-conformance.yml
- group: start
  href: https://artifacts.apis.io/amazon-ses/sandbox/amazon-ses-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amazon-ses-sandbox.yml
- group: design
  href: https://artifacts.apis.io/amazon-ses/asyncapi/amazon-ses-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/amazon-ses-events.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ses/mcp/amazon-ses-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-ses-mcp.yml
- group: build
  href: https://artifacts.apis.io/amazon-ses/mcp/amazon-ses-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-ses-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ses/llms/amazon-ses-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-ses-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ses/llms/amazon-ses-api-reference-llms.txt
  title: Amazon SES API v2 Reference llms.txt
  type: LLMsTxt
  url: llms/amazon-ses-api-reference-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ses/well-known/amazon-ses-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-ses-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ses/well-known/amazon-ses-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ses-security.txt
- group: commercial
  href: https://artifacts.apis.io/amazon-ses/plans/amazon-ses-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-ses-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ses/rate-limits/amazon-ses-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-ses-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ses/finops/amazon-ses-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-ses-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-ses/overlays/amazon-ses-sesv2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-ses-sesv2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amazon-ses/overlays/amazon-ses-email-sending-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-ses-email-sending-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amazon-ses/overlays/amazon-ses-identities-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-ses-identities-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amazon-ses/overlays/amazon-ses-contact-lists-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-ses-contact-lists-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amazon-ses/overlays/amazon-ses-templates-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-ses-templates-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/amazon-ses/collections/amazon-ses.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/amazon-ses.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/amazon-ses/terms/amazon-ses-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-ses-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-ses/compliance/amazon-ses-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-ses-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-ses/ai-preferences/amazon-ses-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-ses-ai-preferences.yml
created: '2024-01-15'
description: Amazon Simple Email Service (SES) is AWS's cloud email platform for sending and receiving mail at scale — marketing, notification and transactional. The current contract is the SES v2 API (version 2019-09-27), an 86-operation REST-JSON service authenticated with AWS Signature Version 4 and reached at a regional endpoint, alongside an SMTP submission interface on ports 25/465/587/2465/2587. It covers email sending and templated bulk sends, domain and address identity verification with DKIM, SPF and DMARC alignment, configuration sets and event publishing to SNS, EventBridge, CloudWatch and Firehose, contact lists and subscription topics, account and configuration-set suppression lists, dedicated IP pools both managed and standard, tenants for per-workload reputation isolation, and Virtual Deliverability Manager for inbox placement and reputation reporting. Mail Manager adds inbound processing with ingress points, traffic policies, rule sets, relays and archives. Every new account
  starts in the SES sandbox, and a published mailbox simulator forces delivery, bounce, complaint and out-of-office outcomes on demand.
examples:
- key_count: 7
  name: Amazon SES Emailmessage Example
  slug: amazon-ses-emailmessage-example
- key_count: 3
  name: Amazon SES Openapi Email Message Example
  slug: amazon-ses-openapi-email-message-example
finops:
- has_sources: true
  method: derived
  name: Amazon SES Finops
  primary_unit: 1,000 emails
  service_category: ''
  slug: amazon-ses-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: CreateAddonInstanceRequest
  property_count: 3
  slug: amazon-ses-create-addon-instance-request
- name: CreateAddonInstanceResponse
  property_count: 1
  slug: amazon-ses-create-addon-instance-response
- name: CreateAddonSubscriptionRequest
  property_count: 3
  slug: amazon-ses-create-addon-subscription-request
- name: CreateAddonSubscriptionResponse
  property_count: 1
  slug: amazon-ses-create-addon-subscription-response
- name: CreateAddressListImportJobRequest
  property_count: 4
  slug: amazon-ses-create-address-list-import-job-request
- name: CreateAddressListImportJobResponse
  property_count: 2
  slug: amazon-ses-create-address-list-import-job-response
- name: CreateAddressListRequest
  property_count: 3
  slug: amazon-ses-create-address-list-request
- name: CreateArchiveRequest
  property_count: 5
  slug: amazon-ses-create-archive-request
- name: CreateArchiveResponse
  property_count: 1
  slug: amazon-ses-create-archive-response
- name: CreateConfigurationSetTrackingOptionsRequest
  property_count: 2
  slug: amazon-ses-create-configuration-set-tracking-options-request
- name: CreateConfigurationSetTrackingOptionsResponse
  property_count: 0
  slug: amazon-ses-create-configuration-set-tracking-options-response
- name: CreateIngressPointRequest
  property_count: 9
  slug: amazon-ses-create-ingress-point-request
- name: CreateReceiptFilterRequest
  property_count: 1
  slug: amazon-ses-create-receipt-filter-request
- name: CreateReceiptFilterResponse
  property_count: 0
  slug: amazon-ses-create-receipt-filter-response
- name: CreateReceiptRuleRequest
  property_count: 3
  slug: amazon-ses-create-receipt-rule-request
- name: CreateReceiptRuleResponse
  property_count: 0
  slug: amazon-ses-create-receipt-rule-response
- name: CreateReceiptRuleSetRequest
  property_count: 1
  slug: amazon-ses-create-receipt-rule-set-request
- name: CreateRelayRequest
  property_count: 6
  slug: amazon-ses-create-relay-request
- name: CreateRelayResponse
  property_count: 1
  slug: amazon-ses-create-relay-response
- name: CreateRuleSetRequest
  property_count: 4
  slug: amazon-ses-create-rule-set-request
- name: CreateTemplateRequest
  property_count: 1
  slug: amazon-ses-create-template-request
- name: CreateTrafficPolicyRequest
  property_count: 6
  slug: amazon-ses-create-traffic-policy-request
- name: DeleteAddressListRequest
  property_count: 1
  slug: amazon-ses-delete-address-list-request
- name: DeleteConfigurationSetTrackingOptionsRequest
  property_count: 1
  slug: amazon-ses-delete-configuration-set-tracking-options-request
- name: DeleteConfigurationSetTrackingOptionsResponse
  property_count: 0
  slug: amazon-ses-delete-configuration-set-tracking-options-response
- name: DeleteIdentityPolicyRequest
  property_count: 2
  slug: amazon-ses-delete-identity-policy-request
- name: DeleteReceiptFilterRequest
  property_count: 1
  slug: amazon-ses-delete-receipt-filter-request
- name: DeleteReceiptFilterResponse
  property_count: 0
  slug: amazon-ses-delete-receipt-filter-response
- name: DeleteReceiptRuleRequest
  property_count: 2
  slug: amazon-ses-delete-receipt-rule-request
- name: DeleteReceiptRuleSetRequest
  property_count: 1
  slug: amazon-ses-delete-receipt-rule-set-request
- name: DeleteRuleSetRequest
  property_count: 1
  slug: amazon-ses-delete-rule-set-request
- name: DeleteTemplateRequest
  property_count: 1
  slug: amazon-ses-delete-template-request
- name: DeleteTrafficPolicyRequest
  property_count: 1
  slug: amazon-ses-delete-traffic-policy-request
- name: DescribeReceiptRuleRequest
  property_count: 2
  slug: amazon-ses-describe-receipt-rule-request
- name: DescribeReceiptRuleResponse
  property_count: 1
  slug: amazon-ses-describe-receipt-rule-response
- name: DescribeReceiptRuleSetRequest
  property_count: 1
  slug: amazon-ses-describe-receipt-rule-set-request
- name: DescribeReceiptRuleSetResponse
  property_count: 2
  slug: amazon-ses-describe-receipt-rule-set-response
- name: EmailSendEmailRequest
  property_count: 13
  slug: amazon-ses-email-send-email-request
- name: EmailMessage
  property_count: 7
  slug: amazon-ses-emailmessage
- name: GetAccountResponse
  property_count: 9
  slug: amazon-ses-get-account-response
- name: GetAddonInstanceRequest
  property_count: 1
  slug: amazon-ses-get-addon-instance-request
- name: GetAddonInstanceResponse
  property_count: 4
  slug: amazon-ses-get-addon-instance-response
- name: GetAddonSubscriptionRequest
  property_count: 1
  slug: amazon-ses-get-addon-subscription-request
- name: GetAddonSubscriptionResponse
  property_count: 3
  slug: amazon-ses-get-addon-subscription-response
- name: GetAddressListImportJobRequest
  property_count: 1
  slug: amazon-ses-get-address-list-import-job-request
- name: GetAddressListImportJobResponse
  property_count: 12
  slug: amazon-ses-get-address-list-import-job-response
- name: GetAddressListRequest
  property_count: 1
  slug: amazon-ses-get-address-list-request
- name: GetAddressListResponse
  property_count: 5
  slug: amazon-ses-get-address-list-response
- name: GetArchiveExportRequest
  property_count: 1
  slug: amazon-ses-get-archive-export-request
- name: GetArchiveExportResponse
  property_count: 7
  slug: amazon-ses-get-archive-export-response
- name: GetArchiveResponse
  property_count: 8
  slug: amazon-ses-get-archive-response
- name: GetArchiveSearchRequest
  property_count: 1
  slug: amazon-ses-get-archive-search-request
- name: GetArchiveSearchResponse
  property_count: 6
  slug: amazon-ses-get-archive-search-response
- name: GetEmailIdentityResponse
  property_count: 10
  slug: amazon-ses-get-email-identity-response
- name: GetIdentityPoliciesRequest
  property_count: 2
  slug: amazon-ses-get-identity-policies-request
- name: GetIdentityPoliciesResponse
  property_count: 1
  slug: amazon-ses-get-identity-policies-response
- name: GetIngressPointRequest
  property_count: 2
  slug: amazon-ses-get-ingress-point-request
- name: GetIngressPointResponse
  property_count: 13
  slug: amazon-ses-get-ingress-point-response
- name: GetRelayResponse
  property_count: 8
  slug: amazon-ses-get-relay-response
- name: GetRuleSetResponse
  property_count: 6
  slug: amazon-ses-get-rule-set-response
- name: GetTemplateRequest
  property_count: 1
  slug: amazon-ses-get-template-request
- name: GetTrafficPolicyResponse
  property_count: 8
  slug: amazon-ses-get-traffic-policy-response
- name: ListAddonInstancesRequest
  property_count: 2
  slug: amazon-ses-list-addon-instances-request
- name: ListAddonInstancesResponse
  property_count: 2
  slug: amazon-ses-list-addon-instances-response
- name: ListAddonSubscriptionsRequest
  property_count: 2
  slug: amazon-ses-list-addon-subscriptions-request
- name: ListAddonSubscriptionsResponse
  property_count: 2
  slug: amazon-ses-list-addon-subscriptions-response
- name: ListAddressListImportJobsRequest
  property_count: 3
  slug: amazon-ses-list-address-list-import-jobs-request
- name: ListAddressListImportJobsResponse
  property_count: 2
  slug: amazon-ses-list-address-list-import-jobs-response
- name: ListAddressListsRequest
  property_count: 2
  slug: amazon-ses-list-address-lists-request
- name: ListAddressListsResponse
  property_count: 2
  slug: amazon-ses-list-address-lists-response
- name: ListArchiveExportsRequest
  property_count: 3
  slug: amazon-ses-list-archive-exports-request
- name: ListArchiveExportsResponse
  property_count: 2
  slug: amazon-ses-list-archive-exports-response
- name: ListArchivesRequest
  property_count: 2
  slug: amazon-ses-list-archives-request
- name: ListArchivesResponse
  property_count: 2
  slug: amazon-ses-list-archives-response
- name: ListIdentityPoliciesRequest
  property_count: 1
  slug: amazon-ses-list-identity-policies-request
- name: ListIdentityPoliciesResponse
  property_count: 1
  slug: amazon-ses-list-identity-policies-response
- name: ListIngressPointsRequest
  property_count: 2
  slug: amazon-ses-list-ingress-points-request
- name: ListIngressPointsResponse
  property_count: 2
  slug: amazon-ses-list-ingress-points-response
- name: ListReceiptFiltersRequest
  property_count: 0
  slug: amazon-ses-list-receipt-filters-request
- name: ListReceiptFiltersResponse
  property_count: 1
  slug: amazon-ses-list-receipt-filters-response
- name: ListReceiptRuleSetsRequest
  property_count: 1
  slug: amazon-ses-list-receipt-rule-sets-request
- name: ListReceiptRuleSetsResponse
  property_count: 2
  slug: amazon-ses-list-receipt-rule-sets-response
- name: ListRelaysRequest
  property_count: 2
  slug: amazon-ses-list-relays-request
- name: ListRelaysResponse
  property_count: 2
  slug: amazon-ses-list-relays-response
- name: ListRuleSetsRequest
  property_count: 2
  slug: amazon-ses-list-rule-sets-request
- name: ListRuleSetsResponse
  property_count: 2
  slug: amazon-ses-list-rule-sets-response
- name: ListTemplatesRequest
  property_count: 2
  slug: amazon-ses-list-templates-request
- name: ListTemplatesResponse
  property_count: 2
  slug: amazon-ses-list-templates-response
- name: ListTrafficPoliciesRequest
  property_count: 2
  slug: amazon-ses-list-traffic-policies-request
- name: ListTrafficPoliciesResponse
  property_count: 2
  slug: amazon-ses-list-traffic-policies-response
- name: EmailMessage
  property_count: 3
  slug: amazon-ses-openapi-email-message
- name: PutEmailIdentityDkimSigningAttributesResponse
  property_count: 3
  slug: amazon-ses-put-email-identity-dkim-signing-attributes-response
- name: PutIdentityPolicyRequest
  property_count: 3
  slug: amazon-ses-put-identity-policy-request
- name: SendBounceRequest
  property_count: 6
  slug: amazon-ses-send-bounce-request
- name: SendBulkEmailRequest
  property_count: 12
  slug: amazon-ses-send-bulk-email-request
- name: SendBulkTemplatedEmailRequest
  property_count: 11
  slug: amazon-ses-send-bulk-templated-email-request
- name: SendEmailRequest
  property_count: 9
  slug: amazon-ses-send-email-request
- name: SendRawEmailRequest
  property_count: 8
  slug: amazon-ses-send-raw-email-request
- name: SendTemplatedEmailRequest
  property_count: 11
  slug: amazon-ses-send-templated-email-request
- name: SetIdentityMailFromDomainRequest
  property_count: 3
  slug: amazon-ses-set-identity-mail-from-domain-request
- name: SetIdentityNotificationTopicRequest
  property_count: 3
  slug: amazon-ses-set-identity-notification-topic-request
- name: StartArchiveExportRequest
  property_count: 7
  slug: amazon-ses-start-archive-export-request
- name: StartArchiveSearchRequest
  property_count: 5
  slug: amazon-ses-start-archive-search-request
- name: StartArchiveSearchResponse
  property_count: 1
  slug: amazon-ses-start-archive-search-response
- name: StopArchiveExportRequest
  property_count: 1
  slug: amazon-ses-stop-archive-export-request
- name: StopArchiveSearchRequest
  property_count: 1
  slug: amazon-ses-stop-archive-search-request
- name: StopArchiveSearchResponse
  property_count: 0
  slug: amazon-ses-stop-archive-search-response
- name: UpdateArchiveRequest
  property_count: 3
  slug: amazon-ses-update-archive-request
- name: UpdateConfigurationSetTrackingOptionsRequest
  property_count: 2
  slug: amazon-ses-update-configuration-set-tracking-options-request
- name: UpdateConfigurationSetTrackingOptionsResponse
  property_count: 0
  slug: amazon-ses-update-configuration-set-tracking-options-response
- name: UpdateIngressPointRequest
  property_count: 7
  slug: amazon-ses-update-ingress-point-request
- name: UpdateReceiptRuleRequest
  property_count: 2
  slug: amazon-ses-update-receipt-rule-request
- name: UpdateRelayRequest
  property_count: 5
  slug: amazon-ses-update-relay-request
- name: UpdateRuleSetRequest
  property_count: 3
  slug: amazon-ses-update-rule-set-request
- name: UpdateTemplateRequest
  property_count: 1
  slug: amazon-ses-update-template-request
- name: UpdateTrafficPolicyRequest
  property_count: 5
  slug: amazon-ses-update-traffic-policy-request
json_structures:
- name: Amazon SES Emailmessage Structure
  property_count: 7
  slug: amazon-ses-emailmessage-structure
- name: Amazon SES Openapi Email Message Structure
  property_count: 3
  slug: amazon-ses-openapi-email-message-structure
- name: Amazon SES Structure
  property_count: 0
  slug: amazon-ses-structure
jsonld:
- class_count: 0
  name: Amazon Ses Context
  property_count: 6
  slug: amazon-ses-context
- class_count: 1
  name: Amazon Ses Emailmessage Context
  property_count: 19
  slug: amazon-ses-emailmessage-context
- class_count: 1
  name: Amazon Ses Openapi Email Message Context
  property_count: 12
  slug: amazon-ses-openapi-email-message-context
layout: provider
mcp_servers:
- description: Remote MCP server at knowledge-mcp.global.api.aws; 5 tools listed.
  name: Amazon SES MCP Server
  slug: amazon-ses-mcp-yml
modified: '2026-08-13'
name: Amazon SES
nav: Providers
network: true
overview: 'Amazon SES is listed with 31 APIs on the [APIs.io](https://apis.io/) network, including Email API, Ses Addon Instance API, Ses Addon Subscription API, and 28 more. Tagged areas include Amazon Web Services, Email, Email Deliverability, Email Service, and Marketing Email.


  The Amazon SES catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 3 Spectral governance rulesets.


  Amazon SES''s developer surface includes developer portal, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 76 more developer resources.'
plans:
- name: Amazon SES Plans Pricing
  plan_count: 12
  slug: amazon-ses-plans-pricing
- name: Amazon SES Price Estimates
  plan_count: 0
  slug: amazon-ses-price-estimates
random_paper: 22
rate_limits:
- limit_count: 24
  name: Amazon SES Rate Limits
  slug: amazon-ses-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon SES — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-ses-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon SES API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: amazon-ses-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon SES API Rules
  rule_count: 22
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 13
  slug: amazon-ses-spectral-rules
score:
  band: exemplar
  composite: 84.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 80.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 84.31
  coverage:
    artifact_dirs: 47
    catalog_earned: 83.0
    catalog_earned_first_party: 24.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 45.5
    contract_quality: 83.3
    developer_ergonomics: 87.2
    discoverability: 75.0
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 84.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-ses/amazon-ses-2026-06-20T171820.png
security:
- kind: authentication
  name: Amazon SES Authentication
  slug: amazon-ses-authentication
  summary_line: apiKey/sigv4/smtp-credentials · 1 scheme
- kind: domain-security
  name: Amazon SES Domain Security
  slug: amazon-ses-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon SES Vulnerability Disclosure
  slug: amazon-ses-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon SES Trust Center
  slug: amazon-ses-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: aws-mail-manager
  slug: aws-mail-manager
- name: aws-ses
  slug: aws-ses
slug: amazon-ses
tags:
- Amazon Web Services
- Email
- Email Deliverability
- Email Service
- Marketing Email
- Notification
- SMTP
- Transactional Email
- Bulk Email
- Email Receiving
- DKIM
- Messaging
- Cloud Infrastructure
website: https://aws.amazon.com/ses/
---
